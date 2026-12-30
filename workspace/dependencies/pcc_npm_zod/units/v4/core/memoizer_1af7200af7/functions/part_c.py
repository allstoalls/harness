# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_bf5b37beb8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bf5b37beb8(state, local_t2p_l120_83e9545801_0, local_t2p_l121_e79894b9e9_1, local_t2p_l122_6062ad4e09_2, local_t2p_l123_b768544202_3, local_t2p_l124_90f030d837_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bf5b37beb8"
    if not _by_value:
        local_t2p_l123_b768544202_3 = local_t2p_l123_b768544202_3._value if not local_t2p_l123_b768544202_3._state else local_t2p_l123_b768544202_3.get()
        local_t2p_l124_90f030d837_4 = local_t2p_l124_90f030d837_4._value if not local_t2p_l124_90f030d837_4._state else local_t2p_l124_90f030d837_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf5b37beb8, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf5b37beb8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf5b37beb8 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "bucket", True, True)
        local_t2p_l125_dfc203f750_6 = value_6
        value_8 = local_t2p_l125_dfc203f750_6
        value_9 = local_t2p_l123_b768544202_3
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "buckets", True)
        local_t2p_l126_a538c967b7_10 = value_10
        value_12 = local_t2p_l126_a538c967b7_10
        value_13 = "get"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l127_ca7e0756c7_15 = value_15
        value_17 = local_t2p_l126_a538c967b7_10
        value_18 = local_t2p_l127_ca7e0756c7_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l128_3a025aedb1_19 = value_19
        value_21 = local_t2p_l128_3a025aedb1_19
        value_22 = local_t2p_l126_a538c967b7_10
        value_23 = local_t2p_l127_ca7e0756c7_15
        value_24 = local_t2p_l124_90f030d837_4
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_25], 1)
        local_t2p_l129_56603719a4_26 = _Cell(value_26)
        value_28 = local_t2p_l129_56603719a4_26
        value_29 = value_28
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_29, True)
        value_31 = value_30
        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_31, True)
        value_33 = local_t2p_l125_dfc203f750_6
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_33, True)
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_34, True)
        value_36 = not (value_35)
        value_37 = value_36
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_38, True)
        if value_39:
            value_40 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "WeakMap", True, True)
            value_41 = _Vector([], 0)
            local_t2p_l130_57da4bd172_41 = _Cell(value_41)
            value_43 = local_t2p_l130_57da4bd172_41
            value_44 = value_43
            value_45 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_40, value_44, True)
            local_t2p_l131_8161343142_45 = value_45
            value_47 = local_t2p_l125_dfc203f750_6
            value_48 = local_t2p_l131_8161343142_45
            value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_47, value_48, True)
            value_50 = local_t2p_l131_8161343142_45
            value_51 = value_50
            value_52 = value_51
            value_53 = local_t2p_l123_b768544202_3
            value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, "buckets", True)
            local_t2p_l132_5f21fb8a24_54 = value_54
            value_56 = local_t2p_l132_5f21fb8a24_54
            value_57 = "set"
            value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
            value_59 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_56, value_58, True)
            local_t2p_l133_93c8fd8dd5_59 = value_59
            value_61 = local_t2p_l132_5f21fb8a24_54
            value_62 = local_t2p_l133_93c8fd8dd5_59
            value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_61, value_62, True)
            local_t2p_l134_a802cd0be7_63 = value_63
            value_65 = local_t2p_l134_a802cd0be7_63
            value_66 = local_t2p_l132_5f21fb8a24_54
            value_67 = local_t2p_l133_93c8fd8dd5_59
            value_68 = local_t2p_l124_90f030d837_4
            value_69 = _Cell(value_68)
            value_70 = local_t2p_l125_dfc203f750_6
            value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70, True)
            value_72 = _Cell(value_71)
            value_73 = _Vector([value_69, value_72], 2)
            local_t2p_l135_096085a258_73 = _Cell(value_73)
            value_75 = local_t2p_l135_096085a258_73
            value_76 = value_75
            value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_65, value_66, value_67, value_76, True)
            value_78 = value_77
        else:
            pass
        value_79 = local_t2p_l125_dfc203f750_6
        value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79, True)
        return value_80
        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_81
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b7773a0014 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b7773a0014(state, local_t2p_l288_8122bdc4d3_0, local_t2p_l289_4cb4af9464_1, local_t2p_l290_3751000242_2, local_t2p_l291_5809a249c8_3, local_t2p_l292_88a9b18506_4, local_t2p_l293_f687b2b006_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b7773a0014"
    if not _by_value:
        local_t2p_l288_8122bdc4d3_0 = local_t2p_l288_8122bdc4d3_0._value if not local_t2p_l288_8122bdc4d3_0._state else local_t2p_l288_8122bdc4d3_0.get()
        local_t2p_l292_88a9b18506_4 = local_t2p_l292_88a9b18506_4._value if not local_t2p_l292_88a9b18506_4._state else local_t2p_l292_88a9b18506_4.get()
        local_t2p_l293_f687b2b006_5 = local_t2p_l293_f687b2b006_5._value if not local_t2p_l293_f687b2b006_5._state else local_t2p_l293_f687b2b006_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7773a0014, unit_2b68c174cbd6, unit_73e301235121, unit_8b34cb6ffd73, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7773a0014:
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_7 as unit_2b68c174cbd6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7773a0014 = True
    try:
        value_7 = local_t2p_l293_f687b2b006_5
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "direction", True)
        value_9 = "backward"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = not (value_11)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        local_t2p_l294_45012bf809_14 = value_14
        value_16 = local_t2p_l294_45012bf809_14
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        if value_17:
            def value_19():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_4ebe2a55a2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_19()
                return _Function(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_4ebe2a55a2, invoke, clone, state._function_code(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_4ebe2a55a2), (state, ))
            value_20 = value_19()
            value_21 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_memoizer_js:12369", "isBackEdge", 2.0, "function isBackEdge(ctx, value) {\n    const backEdges = ctx[STATE]?.backEdges;\n    return backEdges !== undefined && isRef(value) && backEdges.has(value);\n}", True, True, value_20, True)
            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_23 = local_t2p_l293_f687b2b006_5
            value_24 = _Cell(value_23)
            value_25 = local_t2p_l292_88a9b18506_4
            value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "value", True)
            value_27 = _Cell(value_26)
            value_28 = _Vector([value_24, value_27], 2)
            local_t2p_l295_2000fa4f39_28 = _Cell(value_28)
            value_30 = local_t2p_l295_2000fa4f39_28
            value_31 = value_30
            value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_21, value_22, value_31, "isBackEdge", True, True)
            value_18 = value_32
        else:
            value_33 = local_t2p_l294_45012bf809_14
            value_18 = value_33
        value_34 = value_18
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_34, True)
        if value_35:
            value_36 = state.global____npm_cache_packages_e149b34141797f1bdf_374c6076d6
            value_36 = value_36._value if not value_36._state else value_36.get()
            value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_36, "$ZodCyclicError", True)
            value_38 = _Vector([], 0)
            local_t2p_l296_e9b6d1fa5b_38 = _Cell(value_38)
            value_40 = local_t2p_l296_e9b6d1fa5b_38
            value_41 = value_40
            value_42 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_37, value_41, True)
            raise _Thrown("_exception_e18b50ad06c684", value_42, True)
        else:
            pass
        value_43 = local_t2p_l288_8122bdc4d3_0
        value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_43, True)
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_46 = local_t2p_l292_88a9b18506_4
        value_47 = _Cell(value_46)
        value_48 = local_t2p_l293_f687b2b006_5
        value_49 = _Cell(value_48)
        value_50 = _Vector([value_47, value_49], 2)
        local_t2p_l297_2848b409cc_50 = _Cell(value_50)
        value_52 = local_t2p_l297_2848b409cc_50
        value_53 = value_52
        value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_44, value_45, value_53, "base", True, True)
        raise _Return(value_54)
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_55)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_21ea0864d9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_21ea0864d9(state, local_t2p_l320_011cf9de93_0, local_t2p_l321_fbd27d887b_1, local_t2p_l322_de35ee4485_2, local_t2p_l323_ed570822ba_3, local_t2p_l324_b4cf9a5979_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_21ea0864d9"
    if not _by_value:
        local_t2p_l324_b4cf9a5979_4 = local_t2p_l324_b4cf9a5979_4._value if not local_t2p_l324_b4cf9a5979_4._state else local_t2p_l324_b4cf9a5979_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_21ea0864d9, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de201efad446, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_21ea0864d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_8 as unit_de201efad446
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_21ea0864d9 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_a", True, True)
        local_t2p_l325_70cef00322_6 = value_6
        value_8 = local_t2p_l325_70cef00322_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_9, True)
        value_11 = local_t2p_l324_b4cf9a5979_4
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "_zod", True)
        local_t2p_l326_c078a6d1d4_12 = value_12
        value_14 = local_t2p_l325_70cef00322_6
        value_15 = local_t2p_l326_c078a6d1d4_12
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_14, value_15, True)
        value_17 = local_t2p_l326_c078a6d1d4_12
        value_18 = value_17
        value_19 = value_18
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "deferred", True)
        local_t2p_l327_e6eb69a503_20 = value_20
        value_22 = local_t2p_l327_e6eb69a503_20
        value_23 = value_22.tag
        value_24 = value_23 == 0
        value_25 = value_24
        if not value_24:
            value_26 = local_t2p_l327_e6eb69a503_20
            value_27 = value_26.tag
            value_28 = value_27 == 1
            value_25 = value_28
        if value_25:
            value_30 = local_t2p_l325_70cef00322_6
            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30, True)
            local_t2p_l328_670452ffce_31 = value_31
            value_33 = "deferred"
            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
            local_t2p_l329_66e44cccec_34 = value_34
            value_36 = _Vector([], 0)
            local_t2p_l330_a7a556d2e6_36 = _Cell(value_36)
            value_38 = local_t2p_l330_a7a556d2e6_36
            value_39 = value_38
            value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_39, True)
            local_t2p_l331_04a0b96ad3_40 = value_40
            value_42 = local_t2p_l328_670452ffce_31
            value_43 = local_t2p_l329_66e44cccec_34
            value_44 = local_t2p_l331_04a0b96ad3_40
            value_45 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_42, value_43, value_44, True, True)
            value_46 = local_t2p_l331_04a0b96ad3_40
            value_47 = value_46
            value_48 = value_47
            value_29 = value_48
        else:
            value_49 = local_t2p_l327_e6eb69a503_20
            value_29 = value_49
        value_50 = value_29
        value_51 = local_t2p_l324_b4cf9a5979_4
        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_51, "_zod", True)
        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "deferred", True)
        local_t2p_l332_2e8e5cea2c_53 = value_53
        value_55 = local_t2p_l332_2e8e5cea2c_53
        value_56 = "push"
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
        value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_55, value_57, True)
        local_t2p_l333_c4a0bbdee7_58 = value_58
        value_60 = local_t2p_l332_2e8e5cea2c_53
        value_61 = local_t2p_l333_c4a0bbdee7_58
        value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_60, value_61, True)
        local_t2p_l334_b526001ead_62 = value_62
        value_64 = local_t2p_l334_b526001ead_62
        value_65 = local_t2p_l332_2e8e5cea2c_53
        value_66 = local_t2p_l333_c4a0bbdee7_58
        value_67 = local_t2p_l324_b4cf9a5979_4
        value_68 = _Cell(value_67)
        def value_69(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_de201efad446.fn____npm_cache_packages_e149b34141797f1bdf_24942bd87f(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_70 = capture0._value if not capture0._state else capture0.get()
                value_71 = _storage._copy_e18b50ad06c684(value_70, True)
                value_72 = _Cell(value_71)
                return value_69(value_72)
            return _Function(unit_de201efad446.fn____npm_cache_packages_e149b34141797f1bdf_24942bd87f, invoke, clone, state._function_code(unit_de201efad446.fn____npm_cache_packages_e149b34141797f1bdf_24942bd87f), (state, capture0,))
        value_73 = value_69(value_68)
        value_74 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "() => {\n            const base = inst._zod.parse;\n            const wrapped = (payload, ctx) => {\n                // The value is a placeholder a back-edge is still waiting on, so the cycle closes through this transform. Its output can't exist in time to bind.\n                if (ctx.direction !== \"backward\" && isBackEdge(ctx, payload.value))\n                    throw new $ZodCyclicError();\n                return base(payload, ctx);\n            };\n            inst._zod.parse = wrapped;\n            if (inst._zod.run === base)\n                inst._zod.run = wrapped;\n        }", False, True, value_73, True)
        value_75 = _Cell(value_74)
        value_76 = _Vector([value_75], 1)
        local_t2p_l335_a902c26e78_76 = _Cell(value_76)
        value_78 = local_t2p_l335_a902c26e78_76
        value_79 = value_78
        value_80 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_64, value_65, value_66, value_79, True)
        value_81 = value_80
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_82
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8163ff0484 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8163ff0484(state, local_t2p_l477_c38470c0d3_0, local_t2p_l478_ae37251f97_1, local_t2p_l479_05409d6a8c_2, local_t2p_l480_3616a0eccc_3, local_t2p_l481_b96326ab50_4, local_t2p_l482_951451dd01_5, local_t2p_l483_22f2ebc3d5_6, local_t2p_l484_6f79ce13b2_7, local_t2p_l485_5c45851d91_8, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8163ff0484"
    if not _by_value:
        local_t2p_l477_c38470c0d3_0 = local_t2p_l477_c38470c0d3_0._value if not local_t2p_l477_c38470c0d3_0._state else local_t2p_l477_c38470c0d3_0.get()
        local_t2p_l478_ae37251f97_1 = local_t2p_l478_ae37251f97_1._value if not local_t2p_l478_ae37251f97_1._state else local_t2p_l478_ae37251f97_1.get()
        local_t2p_l479_05409d6a8c_2 = local_t2p_l479_05409d6a8c_2._value if not local_t2p_l479_05409d6a8c_2._state else local_t2p_l479_05409d6a8c_2.get()
        local_t2p_l480_3616a0eccc_3 = local_t2p_l480_3616a0eccc_3._value if not local_t2p_l480_3616a0eccc_3._state else local_t2p_l480_3616a0eccc_3.get()
        local_t2p_l481_b96326ab50_4 = local_t2p_l481_b96326ab50_4._value if not local_t2p_l481_b96326ab50_4._state else local_t2p_l481_b96326ab50_4.get()
        local_t2p_l482_951451dd01_5 = local_t2p_l482_951451dd01_5._value if not local_t2p_l482_951451dd01_5._state else local_t2p_l482_951451dd01_5.get()
        local_t2p_l483_22f2ebc3d5_6 = local_t2p_l483_22f2ebc3d5_6._value if not local_t2p_l483_22f2ebc3d5_6._state else local_t2p_l483_22f2ebc3d5_6.get()
        local_t2p_l485_5c45851d91_8 = local_t2p_l485_5c45851d91_8._value if not local_t2p_l485_5c45851d91_8._state else local_t2p_l485_5c45851d91_8.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8163ff0484, unit_cad46ea5357d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8163ff0484:
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_d as unit_cad46ea5357d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8163ff0484 = True
    try:
        value_10 = local_t2p_l477_c38470c0d3_0
        value_11 = local_t2p_l478_ae37251f97_1
        value_12 = local_t2p_l479_05409d6a8c_2
        value_13 = local_t2p_l480_3616a0eccc_3
        value_14 = local_t2p_l481_b96326ab50_4
        value_15 = local_t2p_l485_5c45851d91_8
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l482_951451dd01_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l483_22f2ebc3d5_6
        value_20 = _Cell(value_19)
        value_21 = unit_cad46ea5357d.fn____npm_cache_packages_e149b34141797f1bdf_e4fb445c4e(state, value_10, value_11, value_12, value_13, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_19923d96a8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_19923d96a8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_19923d96a8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_19923d96a8, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_19923d96a8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_19923d96a8 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "PROVEN", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
