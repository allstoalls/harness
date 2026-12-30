# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_0d0d053fdd = False
def fn____npm_cache_packages_e149b34141797f1bdf_0d0d053fdd(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0d0d053fdd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d0d053fdd, unit_6748c8aed5c7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d0d053fdd:
        from pcc_npm_zod.units.v4.core import errors_9b5c07b2a9 as unit_6748c8aed5c7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d0d053fdd = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f1611c447f = False
def fn____npm_cache_packages_e149b34141797f1bdf_f1611c447f(state, local_t2p_l189_8a5c294126_0, local_t2p_l190_f685e4f0ec_1, local_t2p_l191_cb775d94fb_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f1611c447f"
    if not _by_value:
        local_t2p_l189_8a5c294126_0 = local_t2p_l189_8a5c294126_0._value if not local_t2p_l189_8a5c294126_0._state else local_t2p_l189_8a5c294126_0.get()
        local_t2p_l190_f685e4f0ec_1 = local_t2p_l190_f685e4f0ec_1._value if not local_t2p_l190_f685e4f0ec_1._state else local_t2p_l190_f685e4f0ec_1.get()
        local_t2p_l191_cb775d94fb_2 = local_t2p_l191_cb775d94fb_2._value if not local_t2p_l191_cb775d94fb_2._state else local_t2p_l191_cb775d94fb_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1611c447f, unit_0260a531f05d, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1611c447f:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_9 as unit_0260a531f05d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1611c447f = True
    try:
        value_4 = local_t2p_l191_cb775d94fb_2
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_4, "e_1373", "e", False, True)
        value_6 = local_t2p_l191_cb775d94fb_2
        value_7 = local_t2p_l189_8a5c294126_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l190_f685e4f0ec_1
        value_10 = _Cell(value_9)
        def value_11(capture0, capture1):
            def invoke(argument2):
                return unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_64eb98487b(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _storage._copy_e18b50ad06c684(value_12, True)
                value_14 = _Cell(value_13)
                value_15 = capture1._value if not capture1._state else capture1.get()
                value_16 = _Cell(value_15)
                return value_11(value_14, value_16)
            return _Function(unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_64eb98487b, invoke, clone, state._function_code(unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_64eb98487b), (state, capture0, capture1,))
        value_17 = value_11(value_8, value_10)
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_17, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b333834b89 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b333834b89(state, local_t2p_l243_ca8ea9adc4_0, local_t2p_l244_a1c0e986e2_1, local_t2p_l245_2dbae27358_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b333834b89"
    if not _by_value:
        local_t2p_l243_ca8ea9adc4_0 = local_t2p_l243_ca8ea9adc4_0._value if not local_t2p_l243_ca8ea9adc4_0._state else local_t2p_l243_ca8ea9adc4_0.get()
        local_t2p_l244_a1c0e986e2_1 = local_t2p_l244_a1c0e986e2_1._value if not local_t2p_l244_a1c0e986e2_1._state else local_t2p_l244_a1c0e986e2_1.get()
        local_t2p_l245_2dbae27358_2 = local_t2p_l245_2dbae27358_2._value if not local_t2p_l245_2dbae27358_2._state else local_t2p_l245_2dbae27358_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b333834b89, unit_a28d0c353178, unit_dbbe94e869d8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b333834b89:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_6 as unit_dbbe94e869d8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b333834b89 = True
    try:
        value_4 = local_t2p_l245_2dbae27358_2
        value_5 = local_t2p_l245_2dbae27358_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, "_ctx_1089", value_6, True)
        value_8 = local_t2p_l245_2dbae27358_2
        value_9 = local_t2p_l243_ca8ea9adc4_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l244_a1c0e986e2_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_2045cccf4f(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                value_16 = _Cell(value_15)
                value_17 = capture1._value if not capture1._state else capture1.get()
                value_18 = _Cell(value_17)
                return value_13(value_16, value_18)
            return _Function(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_2045cccf4f, invoke, clone, state._function_code(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_2045cccf4f), (state, capture0, capture1,))
        value_19 = value_13(value_10, value_12)
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_19, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ed7b2b3493 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ed7b2b3493(state, local_t2p_l280_ccb2842d97_0, local_t2p_l281_864fd093f5_1, local_t2p_l282_eccd916f33_2, local_t2p_l283_a60f7df81f_3, local_t2p_l284_dfa7d30a39_4, local_t2p_l285_2425caa580_5, local_t2p_l286_8dc26dbca8_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ed7b2b3493"
    if not _by_value:
        local_t2p_l280_ccb2842d97_0 = local_t2p_l280_ccb2842d97_0._value if not local_t2p_l280_ccb2842d97_0._state else local_t2p_l280_ccb2842d97_0.get()
        local_t2p_l284_dfa7d30a39_4 = local_t2p_l284_dfa7d30a39_4._value if not local_t2p_l284_dfa7d30a39_4._state else local_t2p_l284_dfa7d30a39_4.get()
        local_t2p_l285_2425caa580_5 = local_t2p_l285_2425caa580_5._value if not local_t2p_l285_2425caa580_5._state else local_t2p_l285_2425caa580_5.get()
        local_t2p_l286_8dc26dbca8_6 = local_t2p_l286_8dc26dbca8_6._value if not local_t2p_l286_8dc26dbca8_6._state else local_t2p_l286_8dc26dbca8_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed7b2b3493, unit_05c5b9600a1d, unit_16dadfa55a66, unit_232313f05355, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed7b2b3493:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_f as unit_16dadfa55a66
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed7b2b3493 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ctx", False, True)
        local_t2p_l287_01dde00aec_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l288_8122bdc4d3_10 = value_10
        value_12 = local_t2p_l287_01dde00aec_8
        value_13 = local_t2p_l286_8dc26dbca8_6
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l289_4cb4af9464_16 = value_16
            value_18 = local_t2p_l289_4cb4af9464_16
            value_19 = local_t2p_l286_8dc26dbca8_6
            value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_18, value_19, True)
            value_21 = local_t2p_l289_4cb4af9464_16
            value_22 = False
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
            value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "async", value_23, True)
            value_25 = local_t2p_l289_4cb4af9464_16
            value_26 = value_25
            value_15 = value_26
        else:
            value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l290_3751000242_27 = value_27
            value_29 = local_t2p_l290_3751000242_27
            value_30 = False
            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
            value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_29, "async", value_31, True)
            value_33 = local_t2p_l290_3751000242_27
            value_34 = value_33
            value_15 = value_34
        value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_15, True)
        value_36 = local_t2p_l288_8122bdc4d3_10
        value_37 = local_t2p_l284_dfa7d30a39_4
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "_zod", True)
        local_t2p_l291_5809a249c8_38 = value_38
        value_40 = local_t2p_l291_5809a249c8_38
        value_41 = "run"
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
        value_43 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_40, value_42, True)
        local_t2p_l292_88a9b18506_43 = value_43
        value_45 = local_t2p_l291_5809a249c8_38
        value_46 = local_t2p_l292_88a9b18506_43
        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_45, value_46, True)
        local_t2p_l293_f687b2b006_47 = value_47
        value_49 = local_t2p_l293_f687b2b006_47
        value_50 = local_t2p_l291_5809a249c8_38
        value_51 = local_t2p_l292_88a9b18506_43
        value_52 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l294_45012bf809_52 = value_52
        value_54 = local_t2p_l294_45012bf809_52
        value_55 = local_t2p_l285_2425caa580_5
        value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_54, "value", value_55, True)
        value_57 = local_t2p_l294_45012bf809_52
        value_58 = _Vector([], 0)
        local_t2p_l295_2000fa4f39_58 = _Cell(value_58)
        value_60 = local_t2p_l295_2000fa4f39_58
        value_61 = value_60
        value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_61, True)
        value_63 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_57, "issues", value_62, True)
        value_64 = local_t2p_l294_45012bf809_52
        value_65 = value_64
        value_66 = _Cell(value_65)
        value_67 = local_t2p_l287_01dde00aec_8
        value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67, True)
        value_69 = _Cell(value_68)
        value_70 = _Vector([value_66, value_69], 2)
        local_t2p_l296_e9b6d1fa5b_70 = _Cell(value_70)
        value_72 = local_t2p_l296_e9b6d1fa5b_70
        value_73 = value_72
        value_74 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_49, value_50, value_51, value_73, True)
        value_75 = value_74
        value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_36, value_75, True)
        value_77 = local_t2p_l288_8122bdc4d3_10
        value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77, True)
        value_79 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
        value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_78, value_79, True)
        value_81 = value_80
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_81,))
        value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_82, True)
        if value_83:
            value_84 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
            value_84 = value_84._value if not value_84._state else value_84.get()
            value_85 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_84, True)
            value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_85, "$ZodAsyncError", True)
            value_87 = _Vector([], 0)
            local_t2p_l297_2848b409cc_87 = _Cell(value_87)
            value_89 = local_t2p_l297_2848b409cc_87
            value_90 = value_89
            value_91 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_86, value_90, True)
            raise _Thrown("_exception_e18b50ad06c684", value_91, True)
        else:
            pass
        value_92 = local_t2p_l288_8122bdc4d3_10
        value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92, True)
        value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_93, "issues", True)
        value_95 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_94, "length", True)
        value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_95, True)
        if value_96:
            def value_98():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_16dadfa55a66.fn____npm_cache_packages_e149b34141797f1bdf_2261c846c1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_98()
                return _Function(unit_16dadfa55a66.fn____npm_cache_packages_e149b34141797f1bdf_2261c846c1, invoke, clone, state._function_code(unit_16dadfa55a66.fn____npm_cache_packages_e149b34141797f1bdf_2261c846c1), (state, ))
            value_99 = value_98()
            value_100 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_parse_js:2540", "failure", 3.0, "function failure(Err, issues, ctx) {\n    let error;\n    return {\n        success: false,\n        get error() {\n            if (!error) {\n                error = new Err(issues.map((iss) => util.finalizeIssue(iss, ctx, core.config())));\n                // finalizeIssue drops `input`, so the built error holds nothing; keeping the raw issues past this point pins the parsed value for the life of the result\n                issues = undefined;\n                ctx = undefined;\n            }\n            return error;\n        },\n        set error(e) {\n            error = e;\n            // a replacement makes the getter's branch unreachable, so the captures have to go here too\n            issues = undefined;\n            ctx = undefined;\n        },\n    };\n}", True, True, value_99, True)
            value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_102 = local_t2p_l280_ccb2842d97_0
            value_103 = _Cell(value_102)
            value_104 = local_t2p_l288_8122bdc4d3_10
            value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_104, True)
            value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_105, "issues", True)
            value_107 = _Cell(value_106)
            value_108 = local_t2p_l287_01dde00aec_8
            value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_108, True)
            value_110 = _Cell(value_109)
            value_111 = _Vector([value_103, value_107, value_110], 3)
            local_t2p_l298_485020c907_111 = _Cell(value_111)
            value_113 = local_t2p_l298_485020c907_111
            value_114 = value_113
            value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_100, value_101, value_114, "failure", True, True)
            value_97 = value_115
        else:
            value_116 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l299_75376850f1_116 = value_116
            value_118 = local_t2p_l299_75376850f1_116
            value_119 = True
            value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_119,))
            value_121 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_118, "success", value_120, True)
            value_122 = local_t2p_l299_75376850f1_116
            value_123 = local_t2p_l288_8122bdc4d3_10
            value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_123, True)
            value_125 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_124, "value", True)
            value_126 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_122, "data", value_125, True)
            value_127 = local_t2p_l299_75376850f1_116
            value_128 = value_127
            value_97 = value_128
        raise _Return(value_97)
        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_129)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_350bb34351 = False
def fn____npm_cache_packages_e149b34141797f1bdf_350bb34351(state, local_t2p_l384_0b8bfe78f7_0, local_t2p_l385_56d5c46ce1_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_350bb34351"
    if not _by_value:
        local_t2p_l384_0b8bfe78f7_0 = local_t2p_l384_0b8bfe78f7_0._value if not local_t2p_l384_0b8bfe78f7_0._state else local_t2p_l384_0b8bfe78f7_0.get()
        local_t2p_l385_56d5c46ce1_1 = local_t2p_l385_56d5c46ce1_1._value if not local_t2p_l385_56d5c46ce1_1._state else local_t2p_l385_56d5c46ce1_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_350bb34351, unit_a28d0c353178, unit_fb5019f0c468
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_350bb34351:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_4 as unit_fb5019f0c468
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_350bb34351 = True
    try:
        value_3 = local_t2p_l385_56d5c46ce1_1
        value_4 = local_t2p_l385_56d5c46ce1_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l384_0b8bfe78f7_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_be34798ab8(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _storage._copy_e18b50ad06c684(value_9, True)
                value_11 = _Cell(value_10)
                return value_8(value_11)
            return _Function(unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_be34798ab8, invoke, clone, state._function_code(unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_be34798ab8), (state, capture0,))
        value_12 = value_8(value_7)
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_12, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dc32bd1495 = False
def fn____npm_cache_packages_e149b34141797f1bdf_dc32bd1495(state, local_t2p_l390_a7b6cdc305_0, local_t2p_l391_0a6d4143c5_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dc32bd1495"
    if not _by_value:
        local_t2p_l390_a7b6cdc305_0 = local_t2p_l390_a7b6cdc305_0._value if not local_t2p_l390_a7b6cdc305_0._state else local_t2p_l390_a7b6cdc305_0.get()
        local_t2p_l391_0a6d4143c5_1 = local_t2p_l391_0a6d4143c5_1._value if not local_t2p_l391_0a6d4143c5_1._state else local_t2p_l391_0a6d4143c5_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc32bd1495, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fb5019f0c468
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc32bd1495:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_4 as unit_fb5019f0c468
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc32bd1495 = True
    try:
        value_3 = local_t2p_l391_0a6d4143c5_1
        value_4 = local_t2p_l391_0a6d4143c5_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "result_3437", True)
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
        value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_5, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_9, True)
        value_11 = local_t2p_l391_0a6d4143c5_1
        value_12 = local_t2p_l390_a7b6cdc305_0
        value_13 = _Cell(value_12)
        def value_14(capture0):
            def invoke(argument1):
                return unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_b7db0521a1(state, capture0, _Cell(argument1))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                value_17 = _Cell(value_16)
                return value_14(value_17)
            return _Function(unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_b7db0521a1, invoke, clone, state._function_code(unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_b7db0521a1), (state, capture0,))
        value_18 = value_14(value_13)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e81296a14f = False
def fn____npm_cache_packages_e149b34141797f1bdf_e81296a14f(state, local_t2p_l458_738c2d6f83_0, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e81296a14f"
    if not _by_value:
        local_t2p_l458_738c2d6f83_0 = local_t2p_l458_738c2d6f83_0._value if not local_t2p_l458_738c2d6f83_0._state else local_t2p_l458_738c2d6f83_0.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e81296a14f, unit_a28d0c353178, unit_aec0e51b2d6e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e81296a14f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_3 as unit_aec0e51b2d6e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e81296a14f = True
    try:
        value_2 = local_t2p_l458_738c2d6f83_0
        value_3 = local_t2p_l458_738c2d6f83_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        def value_5():
            def invoke(argument0):
                return unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_dc53c1e59b(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_dc53c1e59b, invoke, clone, state._function_code(unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_dc53c1e59b), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_2, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b4ae2808e1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b4ae2808e1(state, local_t2p_l460_9b507ad7c4_0, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b4ae2808e1"
    if not _by_value:
        local_t2p_l460_9b507ad7c4_0 = local_t2p_l460_9b507ad7c4_0._value if not local_t2p_l460_9b507ad7c4_0._state else local_t2p_l460_9b507ad7c4_0.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b4ae2808e1, unit_0260a531f05d, unit_0c8101eb7a9e, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b4ae2808e1:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_9 as unit_0260a531f05d
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_1 as unit_0c8101eb7a9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b4ae2808e1 = True
    try:
        value_2 = local_t2p_l460_9b507ad7c4_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_2, True)
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_3, True)
        if value_4:
            value_5 = local_t2p_l460_9b507ad7c4_0
            def value_6():
                def invoke(argument0):
                    return unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_63976487d0(state, _Cell(argument0))
                def clone():
                    return value_6()
                return _Function(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_63976487d0, invoke, clone, state._function_code(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_63976487d0), (state, ))
            value_7 = value_6()
            value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_7, True)
        else:
            value_9 = local_t2p_l460_9b507ad7c4_0
            def value_10():
                def invoke(argument0):
                    return unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_ccbdfe9ec0(state, _Cell(argument0))
                def clone():
                    return value_10()
                return _Function(unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_ccbdfe9ec0, invoke, clone, state._function_code(unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_ccbdfe9ec0), (state, ))
            value_11 = value_10()
            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bda21cdbed = False
def fn____npm_cache_packages_e149b34141797f1bdf_bda21cdbed(state, local_t2p_l474_1c07885d0b_0, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bda21cdbed"
    if not _by_value:
        local_t2p_l474_1c07885d0b_0 = local_t2p_l474_1c07885d0b_0._value if not local_t2p_l474_1c07885d0b_0._state else local_t2p_l474_1c07885d0b_0.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bda21cdbed, unit_0c8101eb7a9e, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bda21cdbed:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_1 as unit_0c8101eb7a9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bda21cdbed = True
    try:
        value_2 = local_t2p_l474_1c07885d0b_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_2, "ctx_5594", "ctx", False, True)
        value_4 = local_t2p_l474_1c07885d0b_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_4, "result_5711", "result", True, True)
        value_6 = local_t2p_l474_1c07885d0b_0
        def value_7():
            def invoke(argument0):
                return unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_3e46219734(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_3e46219734, invoke, clone, state._function_code(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_3e46219734), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e1dda35d5b = False
def fn____npm_cache_packages_e149b34141797f1bdf_e1dda35d5b(state, local_t2p_l548_ea772ff224_0, local_t2p_l549_ee579b0f4e_1, local_t2p_l550_f2642d36b1_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e1dda35d5b"
    if not _by_value:
        local_t2p_l550_f2642d36b1_2 = local_t2p_l550_f2642d36b1_2._value if not local_t2p_l550_f2642d36b1_2._state else local_t2p_l550_f2642d36b1_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e1dda35d5b, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e1dda35d5b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e1dda35d5b = True
    try:
        value_4 = local_t2p_l550_f2642d36b1_2
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_4, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_db19a8b560 = False
def fn____npm_cache_packages_e149b34141797f1bdf_db19a8b560(state, local_t2p_l554_0f472eb6b2_0, local_t2p_l555_dfdcbc3755_1, local_t2p_l556_15b400df29_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_db19a8b560"
    if not _by_value:
        local_t2p_l554_0f472eb6b2_0 = local_t2p_l554_0f472eb6b2_0._value if not local_t2p_l554_0f472eb6b2_0._state else local_t2p_l554_0f472eb6b2_0.get()
        local_t2p_l555_dfdcbc3755_1 = local_t2p_l555_dfdcbc3755_1._value if not local_t2p_l555_dfdcbc3755_1._state else local_t2p_l555_dfdcbc3755_1.get()
        local_t2p_l556_15b400df29_2 = local_t2p_l556_15b400df29_2._value if not local_t2p_l556_15b400df29_2._state else local_t2p_l556_15b400df29_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_db19a8b560, unit_5c9e608c7107, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_db19a8b560:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_5 as unit_5c9e608c7107
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_db19a8b560 = True
    try:
        value_4 = local_t2p_l556_15b400df29_2
        value_5 = local_t2p_l556_15b400df29_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = local_t2p_l554_0f472eb6b2_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l555_dfdcbc3755_1
        value_10 = _Cell(value_9)
        def value_11(capture0, capture1):
            def invoke(argument2):
                return unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_c88d355445(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                value_14 = capture1._value if not capture1._state else capture1.get()
                value_15 = _Cell(value_14)
                return value_11(value_13, value_15)
            return _Function(unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_c88d355445, invoke, clone, state._function_code(unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_c88d355445), (state, capture0, capture1,))
        value_16 = value_11(value_8, value_10)
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_4, value_6, value_16, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_305afaf200 = False
def fn____npm_cache_packages_e149b34141797f1bdf_305afaf200(state, local_t2p_l614_a15f3c9119_0, local_t2p_l615_35d3ad9da5_1, local_t2p_l616_95e6760c10_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_305afaf200"
    if not _by_value:
        local_t2p_l616_95e6760c10_2 = local_t2p_l616_95e6760c10_2._value if not local_t2p_l616_95e6760c10_2._state else local_t2p_l616_95e6760c10_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_305afaf200, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_305afaf200:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_305afaf200 = True
    try:
        value_4 = local_t2p_l616_95e6760c10_2
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_4, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c9722a29f0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c9722a29f0(state, local_t2p_l620_e3a4465859_0, local_t2p_l621_978a7447ec_1, local_t2p_l622_45ac3b43a3_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c9722a29f0"
    if not _by_value:
        local_t2p_l620_e3a4465859_0 = local_t2p_l620_e3a4465859_0._value if not local_t2p_l620_e3a4465859_0._state else local_t2p_l620_e3a4465859_0.get()
        local_t2p_l621_978a7447ec_1 = local_t2p_l621_978a7447ec_1._value if not local_t2p_l621_978a7447ec_1._state else local_t2p_l621_978a7447ec_1.get()
        local_t2p_l622_45ac3b43a3_2 = local_t2p_l622_45ac3b43a3_2._value if not local_t2p_l622_45ac3b43a3_2._state else local_t2p_l622_45ac3b43a3_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c9722a29f0, unit_a28d0c353178, unit_e3124f21a6ed
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c9722a29f0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_2 as unit_e3124f21a6ed
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c9722a29f0 = True
    try:
        value_4 = local_t2p_l622_45ac3b43a3_2
        value_5 = local_t2p_l622_45ac3b43a3_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = local_t2p_l620_e3a4465859_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l621_978a7447ec_1
        value_10 = _Cell(value_9)
        def value_11(capture0, capture1):
            def invoke(argument2):
                return unit_e3124f21a6ed.fn____npm_cache_packages_e149b34141797f1bdf_1ea1b9bdaf(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                value_14 = capture1._value if not capture1._state else capture1.get()
                value_15 = _Cell(value_14)
                return value_11(value_13, value_15)
            return _Function(unit_e3124f21a6ed.fn____npm_cache_packages_e149b34141797f1bdf_1ea1b9bdaf, invoke, clone, state._function_code(unit_e3124f21a6ed.fn____npm_cache_packages_e149b34141797f1bdf_1ea1b9bdaf), (state, capture0, capture1,))
        value_16 = value_11(value_8, value_10)
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_4, value_6, value_16, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b87b86b348 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b87b86b348(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b87b86b348"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b87b86b348, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b87b86b348:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b87b86b348 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e3fed72bda
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bb37a7aad1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bb37a7aad1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bb37a7aad1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb37a7aad1, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb37a7aad1:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb37a7aad1 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9bad1d4313
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_953ab821fb = False
def fn____npm_cache_packages_e149b34141797f1bdf_953ab821fb(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_953ab821fb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_953ab821fb, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_953ab821fb:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_953ab821fb = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "COMPILE_FALLBACK", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fd99069719 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fd99069719(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fd99069719"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd99069719, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd99069719:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd99069719 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_safeEncodeAsync", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
