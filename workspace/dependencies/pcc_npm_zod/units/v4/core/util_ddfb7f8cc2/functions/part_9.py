# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_e6a780594c = False
def fn____npm_cache_packages_e149b34141797f1bdf_e6a780594c(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e6a780594c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e6a780594c, unit_73e301235121, unit_9cf40e83cb9a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e6a780594c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e6a780594c = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        value_6 = "Unexpected value in exhaustive check"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_8], 1)
        local_t2p_l20_414de710bd_9 = _Cell(value_9)
        value_11 = local_t2p_l20_414de710bd_9
        value_12 = value_11
        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_5, value_12, True)
        raise _Thrown("_exception_e18b50ad06c684", value_13, True)
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_14)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a775a9f253 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a775a9f253(state, local_t2p_l308_3e54626ab3_0, local_t2p_l309_1a90556cb8_1, local_t2p_l310_3975a271aa_2, local_t2p_l311_53ad2dc0e0_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a775a9f253"
    if not _by_value:
        local_t2p_l311_53ad2dc0e0_3 = local_t2p_l311_53ad2dc0e0_3._value if not local_t2p_l311_53ad2dc0e0_3._state else local_t2p_l311_53ad2dc0e0_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a775a9f253, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a775a9f253:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a775a9f253 = True
    try:
        value_5 = local_t2p_l311_53ad2dc0e0_3
        local_t2p_l312_ab6f8b126c_5 = value_5
        value_7 = local_t2p_l312_ab6f8b126c_5
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = _storage._equal_e18b50ad06c684(value_7, value_8)
        if value_9:
            value_11 = 10.0
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_11,))
            value_10 = value_12
        else:
            value_13 = local_t2p_l312_ab6f8b126c_5
            value_10 = value_13
        value_14 = value_10
        local_t2p_l313_f74b5ddcdd_14 = value_14
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "chars", False, True)
        local_t2p_l314_1c638b37ab_16 = value_16
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "str", True, True)
        local_t2p_l315_124c45f2b1_18 = value_18
        value_20 = local_t2p_l314_1c638b37ab_16
        value_21 = "abcdefghijklmnopqrstuvwxyz"
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
        value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_22, True)
        value_24 = local_t2p_l315_124c45f2b1_18
        value_25 = ""
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_26, True)
        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
        local_t2p_l316_152145f1e3_28 = _Cell(value_28)
        value_30 = local_t2p_l316_152145f1e3_28._value if not local_t2p_l316_152145f1e3_28._state else local_t2p_l316_152145f1e3_28.get()
        value_31 = 0.0
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_31,))
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_30, value_32, True)
        value_34 = local_t2p_l316_152145f1e3_28._value if not local_t2p_l316_152145f1e3_28._state else local_t2p_l316_152145f1e3_28.get()
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_34, True)
        local_t2p_l316_152145f1e3_28._value = value_35
        local_t2p_l316_152145f1e3_28._state = 0
        while True:
            value_36 = local_t2p_l316_152145f1e3_28._value if not local_t2p_l316_152145f1e3_28._state else local_t2p_l316_152145f1e3_28.get()
            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36, True)
            value_38 = local_t2p_l313_f74b5ddcdd_14
            value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_37, value_38, "Lt", True)
            value_40 = value_39
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_40,))
            value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_41, True)
            value_43 = value_42
            if not value_43:
                break
            try:
                value_44 = local_t2p_l315_124c45f2b1_18
                value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_44, "str", True)
                local_t2p_l317_421895d534_45 = value_45
                value_47 = local_t2p_l317_421895d534_45
                value_48 = local_t2p_l314_1c638b37ab_16
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48, True)
                value_50 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
                local_t2p_l318_9016ab678c_50 = value_50
                value_52 = local_t2p_l318_9016ab678c_50
                value_53 = "floor"
                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_52, value_54, True)
                local_t2p_l319_55f9447d0a_55 = value_55
                value_57 = local_t2p_l318_9016ab678c_50
                value_58 = local_t2p_l319_55f9447d0a_55
                value_59 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_57, value_58, True)
                local_t2p_l320_011cf9de93_59 = value_59
                value_61 = local_t2p_l320_011cf9de93_59
                value_62 = local_t2p_l318_9016ab678c_50
                value_63 = local_t2p_l319_55f9447d0a_55
                def value_64():
                    nonlocal local_t2p_l311_53ad2dc0e0_3
                    value_65 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
                    local_t2p_l321_fbd27d887b_65 = value_65
                    value_67 = local_t2p_l321_fbd27d887b_65
                    value_68 = "random"
                    value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                    value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_67, value_69, True)
                    local_t2p_l322_de35ee4485_70 = value_70
                    value_72 = local_t2p_l321_fbd27d887b_65
                    value_73 = local_t2p_l322_de35ee4485_70
                    value_74 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_72, value_73, True)
                    local_t2p_l323_ed570822ba_74 = value_74
                    value_76 = local_t2p_l323_ed570822ba_74
                    value_77 = local_t2p_l321_fbd27d887b_65
                    value_78 = local_t2p_l322_de35ee4485_70
                    value_79 = _Vector([], 0)
                    local_t2p_l324_b4cf9a5979_79 = _Cell(value_79)
                    value_81 = local_t2p_l324_b4cf9a5979_79
                    value_82 = value_81
                    value_83 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_76, value_77, value_78, value_82, True)
                    value_84 = value_83
                    return value_84
                value_85 = value_64()
                value_86 = local_t2p_l314_1c638b37ab_16
                value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86, True)
                value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_87, "length", True)
                value_89 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_85, value_88, True)
                value_90 = _Cell(value_89)
                value_91 = _Vector([value_90], 1)
                local_t2p_l325_70cef00322_91 = _Cell(value_91)
                value_93 = local_t2p_l325_70cef00322_91
                value_94 = value_93
                value_95 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_61, value_62, value_63, value_94, True)
                value_96 = value_95
                value_97 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_49, value_96, True)
                value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_47, value_97, True)
                local_t2p_l326_c078a6d1d4_98 = value_98
                value_100 = local_t2p_l315_124c45f2b1_18
                value_101 = local_t2p_l326_c078a6d1d4_98
                value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_100, value_101, True)
                value_103 = local_t2p_l326_c078a6d1d4_98
                value_104 = value_103
                value_105 = value_104
                value_106 = value_105
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_107 = local_t2p_l316_152145f1e3_28._value if not local_t2p_l316_152145f1e3_28._state else local_t2p_l316_152145f1e3_28.get()
                value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_107, True)
                local_t2p_l316_152145f1e3_28._value = value_108
                local_t2p_l316_152145f1e3_28._state = 0
                value_109 = local_t2p_l316_152145f1e3_28._value if not local_t2p_l316_152145f1e3_28._state else local_t2p_l316_152145f1e3_28.get()
                value_110 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_109, "i", True)
                value_111 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_110, True)
                local_t2p_l327_e6eb69a503_111 = value_111
                value_113 = local_t2p_l327_e6eb69a503_111
                value_114 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_113, 1.0, True)
                local_t2p_l328_670452ffce_114 = value_114
                value_116 = local_t2p_l316_152145f1e3_28._value if not local_t2p_l316_152145f1e3_28._state else local_t2p_l316_152145f1e3_28.get()
                value_117 = local_t2p_l328_670452ffce_114
                value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_116, value_117, True)
                value_119 = local_t2p_l327_e6eb69a503_111
                value_120 = value_119
            except _Continue:
                continue
            except _Break:
                break
        value_121 = local_t2p_l315_124c45f2b1_18
        value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121, True)
        return value_122
        value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_123
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_46c312678b = False
def fn____npm_cache_packages_e149b34141797f1bdf_46c312678b(state, local_t2p_l684_6b13b4dad6_0, local_t2p_l685_bed57af6b0_1, local_t2p_l686_92366ffb5a_2, local_t2p_l687_bc56bf406b_3, local_t2p_l688_493fa9e565_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_46c312678b"
    if not _by_value:
        local_t2p_l687_bc56bf406b_3 = local_t2p_l687_bc56bf406b_3._value if not local_t2p_l687_bc56bf406b_3._state else local_t2p_l687_bc56bf406b_3.get()
        local_t2p_l688_493fa9e565_4 = local_t2p_l688_493fa9e565_4._value if not local_t2p_l688_493fa9e565_4._state else local_t2p_l688_493fa9e565_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_46c312678b, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_46c312678b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_46c312678b = True
    try:
        value_6 = local_t2p_l688_493fa9e565_4
        local_t2p_l689_b1b645e8d3_6 = value_6
        value_8 = local_t2p_l689_b1b645e8d3_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = _storage._equal_e18b50ad06c684(value_8, value_9)
        if value_10:
            value_12 = 0.0
            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_12,))
            value_11 = value_13
        else:
            value_14 = local_t2p_l689_b1b645e8d3_6
            value_11 = value_14
        value_15 = value_11
        local_t2p_l690_e5fb00f723_15 = value_15
        value_17 = local_t2p_l687_bc56bf406b_3
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "aborted", True)
        value_19 = True
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
        value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_18, value_20, True)
        value_22 = value_21
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23, True)
        if value_24:
            value_25 = True
            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
            return value_26
        else:
            pass
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
        local_t2p_l691_23161ab220_27 = _Cell(value_27)
        value_29 = local_t2p_l691_23161ab220_27._value if not local_t2p_l691_23161ab220_27._state else local_t2p_l691_23161ab220_27.get()
        value_30 = local_t2p_l690_e5fb00f723_15
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_30, True)
        value_32 = local_t2p_l691_23161ab220_27._value if not local_t2p_l691_23161ab220_27._state else local_t2p_l691_23161ab220_27.get()
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_32, True)
        local_t2p_l691_23161ab220_27._value = value_33
        local_t2p_l691_23161ab220_27._state = 0
        while True:
            value_34 = local_t2p_l691_23161ab220_27._value if not local_t2p_l691_23161ab220_27._state else local_t2p_l691_23161ab220_27.get()
            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
            value_36 = local_t2p_l687_bc56bf406b_3
            value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "issues", True)
            value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "length", True)
            value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_35, value_38, "Lt", True)
            value_40 = value_39
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_40,))
            value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_41, True)
            value_43 = value_42
            if not value_43:
                break
            try:
                value_44 = local_t2p_l687_bc56bf406b_3
                value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, "issues", True)
                value_46 = local_t2p_l691_23161ab220_27._value if not local_t2p_l691_23161ab220_27._state else local_t2p_l691_23161ab220_27.get()
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
                value_48 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_45, value_47, True)
                local_t2p_l692_134db50d7d_48 = value_48
                value_50 = local_t2p_l692_134db50d7d_48
                value_51 = value_50.tag
                value_52 = value_51 == 0
                value_53 = value_52
                if not value_52:
                    value_54 = local_t2p_l692_134db50d7d_48
                    value_55 = value_54.tag
                    value_56 = value_55 == 1
                    value_53 = value_56
                if value_53:
                    value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_57 = value_58
                else:
                    value_59 = local_t2p_l692_134db50d7d_48
                    value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "continue", True)
                    value_57 = value_60
                value_61 = value_57
                value_62 = True
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
                value_64 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_61, value_63, True)
                value_65 = not (value_64)
                value_66 = value_65
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_66,))
                value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_67, True)
                if value_68:
                    value_69 = True
                    value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_69,))
                    return value_70
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_71 = local_t2p_l691_23161ab220_27._value if not local_t2p_l691_23161ab220_27._state else local_t2p_l691_23161ab220_27.get()
                value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_71, True)
                local_t2p_l691_23161ab220_27._value = value_72
                local_t2p_l691_23161ab220_27._state = 0
                value_73 = local_t2p_l691_23161ab220_27._value if not local_t2p_l691_23161ab220_27._state else local_t2p_l691_23161ab220_27.get()
                value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_73, "i", True)
                value_75 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_74, True)
                local_t2p_l693_291882e2f9_75 = value_75
                value_77 = local_t2p_l693_291882e2f9_75
                value_78 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_77, 1.0, True)
                local_t2p_l694_4663863b8a_78 = value_78
                value_80 = local_t2p_l691_23161ab220_27._value if not local_t2p_l691_23161ab220_27._state else local_t2p_l691_23161ab220_27.get()
                value_81 = local_t2p_l694_4663863b8a_78
                value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_80, value_81, True)
                value_83 = local_t2p_l693_291882e2f9_75
                value_84 = value_83
            except _Continue:
                continue
            except _Break:
                break
        value_85 = False
        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_85,))
        return value_86
        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_87
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5d54a5ea61 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5d54a5ea61(state, local_t2p_l695_c036deef79_0, local_t2p_l696_cdc11a75b6_1, local_t2p_l697_7c5a81d2ed_2, local_t2p_l698_842daee19c_3, local_t2p_l699_7be156771c_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5d54a5ea61"
    if not _by_value:
        local_t2p_l698_842daee19c_3 = local_t2p_l698_842daee19c_3._value if not local_t2p_l698_842daee19c_3._state else local_t2p_l698_842daee19c_3.get()
        local_t2p_l699_7be156771c_4 = local_t2p_l699_7be156771c_4._value if not local_t2p_l699_7be156771c_4._state else local_t2p_l699_7be156771c_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5d54a5ea61, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5d54a5ea61:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5d54a5ea61 = True
    try:
        value_6 = local_t2p_l699_7be156771c_4
        local_t2p_l700_7aaa304b72_6 = value_6
        value_8 = local_t2p_l700_7aaa304b72_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = _storage._equal_e18b50ad06c684(value_8, value_9)
        if value_10:
            value_12 = 0.0
            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_12,))
            value_11 = value_13
        else:
            value_14 = local_t2p_l700_7aaa304b72_6
            value_11 = value_14
        value_15 = value_11
        local_t2p_l701_5f794eb7c4_15 = value_15
        value_17 = local_t2p_l698_842daee19c_3
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "aborted", True)
        value_19 = True
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
        value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_18, value_20, True)
        value_22 = value_21
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23, True)
        if value_24:
            value_25 = True
            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
            return value_26
        else:
            pass
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
        local_t2p_l702_aeca9e656a_27 = _Cell(value_27)
        value_29 = local_t2p_l702_aeca9e656a_27._value if not local_t2p_l702_aeca9e656a_27._state else local_t2p_l702_aeca9e656a_27.get()
        value_30 = local_t2p_l701_5f794eb7c4_15
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_30, True)
        value_32 = local_t2p_l702_aeca9e656a_27._value if not local_t2p_l702_aeca9e656a_27._state else local_t2p_l702_aeca9e656a_27.get()
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_32, True)
        local_t2p_l702_aeca9e656a_27._value = value_33
        local_t2p_l702_aeca9e656a_27._state = 0
        while True:
            value_34 = local_t2p_l702_aeca9e656a_27._value if not local_t2p_l702_aeca9e656a_27._state else local_t2p_l702_aeca9e656a_27.get()
            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
            value_36 = local_t2p_l698_842daee19c_3
            value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "issues", True)
            value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "length", True)
            value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_35, value_38, "Lt", True)
            value_40 = value_39
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_40,))
            value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_41, True)
            value_43 = value_42
            if not value_43:
                break
            try:
                value_44 = local_t2p_l698_842daee19c_3
                value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, "issues", True)
                value_46 = local_t2p_l702_aeca9e656a_27._value if not local_t2p_l702_aeca9e656a_27._state else local_t2p_l702_aeca9e656a_27.get()
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
                value_48 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_45, value_47, True)
                local_t2p_l703_80f3c30de0_48 = value_48
                value_50 = local_t2p_l703_80f3c30de0_48
                value_51 = value_50.tag
                value_52 = value_51 == 0
                value_53 = value_52
                if not value_52:
                    value_54 = local_t2p_l703_80f3c30de0_48
                    value_55 = value_54.tag
                    value_56 = value_55 == 1
                    value_53 = value_56
                if value_53:
                    value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_57 = value_58
                else:
                    value_59 = local_t2p_l703_80f3c30de0_48
                    value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "continue", True)
                    value_57 = value_60
                value_61 = value_57
                value_62 = False
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
                value_64 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_61, value_63, True)
                value_65 = value_64
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_65,))
                value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_66, True)
                if value_67:
                    value_68 = True
                    value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_68,))
                    return value_69
                else:
                    pass
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_70 = local_t2p_l702_aeca9e656a_27._value if not local_t2p_l702_aeca9e656a_27._state else local_t2p_l702_aeca9e656a_27.get()
                value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_70, True)
                local_t2p_l702_aeca9e656a_27._value = value_71
                local_t2p_l702_aeca9e656a_27._state = 0
                value_72 = local_t2p_l702_aeca9e656a_27._value if not local_t2p_l702_aeca9e656a_27._state else local_t2p_l702_aeca9e656a_27.get()
                value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_72, "i", True)
                value_74 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_73, True)
                local_t2p_l704_98633b8250_74 = value_74
                value_76 = local_t2p_l704_98633b8250_74
                value_77 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_76, 1.0, True)
                local_t2p_l705_e7f5534963_77 = value_77
                value_79 = local_t2p_l702_aeca9e656a_27._value if not local_t2p_l702_aeca9e656a_27._state else local_t2p_l702_aeca9e656a_27.get()
                value_80 = local_t2p_l705_e7f5534963_77
                value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_79, value_80, True)
                value_82 = local_t2p_l704_98633b8250_74
                value_83 = value_82
            except _Continue:
                continue
            except _Break:
                break
        value_84 = False
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_84,))
        return value_85
        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_86
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3800b6ad9a = False
def fn____npm_cache_packages_e149b34141797f1bdf_3800b6ad9a(state, local_t2p_l745_f8b0d923a9_0, local_t2p_l746_59fb67cb5d_1, local_t2p_l747_6887dac200_2, local_t2p_l748_c69dc87999_3, local_t2p_l749_43b5bcfde9_4, local_t2p_l750_a99328a5cb_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3800b6ad9a"
    if not _by_value:
        local_t2p_l748_c69dc87999_3 = local_t2p_l748_c69dc87999_3._value if not local_t2p_l748_c69dc87999_3._state else local_t2p_l748_c69dc87999_3.get()
        local_t2p_l749_43b5bcfde9_4 = local_t2p_l749_43b5bcfde9_4._value if not local_t2p_l749_43b5bcfde9_4._state else local_t2p_l749_43b5bcfde9_4.get()
        local_t2p_l750_a99328a5cb_5 = local_t2p_l750_a99328a5cb_5._value if not local_t2p_l750_a99328a5cb_5._state else local_t2p_l750_a99328a5cb_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3800b6ad9a, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3800b6ad9a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3800b6ad9a = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_a", True, True)
        local_t2p_l751_0ff01b33b6_7 = value_7
        value_9 = local_t2p_l751_0ff01b33b6_7
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_10, True)
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
        local_t2p_l752_f592c34038_12 = _Cell(value_12)
        value_14 = local_t2p_l752_f592c34038_12._value if not local_t2p_l752_f592c34038_12._state else local_t2p_l752_f592c34038_12.get()
        value_15 = local_t2p_l749_43b5bcfde9_4
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_15, True)
        value_17 = local_t2p_l752_f592c34038_12._value if not local_t2p_l752_f592c34038_12._state else local_t2p_l752_f592c34038_12.get()
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_17, True)
        local_t2p_l752_f592c34038_12._value = value_18
        local_t2p_l752_f592c34038_12._state = 0
        while True:
            value_19 = local_t2p_l752_f592c34038_12._value if not local_t2p_l752_f592c34038_12._state else local_t2p_l752_f592c34038_12.get()
            value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19, True)
            value_21 = local_t2p_l748_c69dc87999_3
            value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "length", True)
            value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_20, value_22, "Lt", True)
            value_24 = value_23
            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
            value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25, True)
            value_27 = value_26
            if not value_27:
                break
            try:
                value_28 = local_t2p_l748_c69dc87999_3
                value_29 = local_t2p_l752_f592c34038_12._value if not local_t2p_l752_f592c34038_12._state else local_t2p_l752_f592c34038_12.get()
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29, True)
                value_31 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_28, value_30, True)
                local_t2p_l753_373fe7cb50_31 = value_31
                value_33 = local_t2p_l751_0ff01b33b6_7
                value_34 = local_t2p_l753_373fe7cb50_31
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_33, value_34, True)
                value_36 = local_t2p_l753_373fe7cb50_31
                value_37 = value_36
                value_38 = value_37
                value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "schema", True)
                local_t2p_l754_13cbea76dc_39 = value_39
                value_41 = local_t2p_l754_13cbea76dc_39
                value_42 = value_41.tag
                value_43 = value_42 == 0
                value_44 = value_43
                if not value_43:
                    value_45 = local_t2p_l754_13cbea76dc_39
                    value_46 = value_45.tag
                    value_47 = value_46 == 1
                    value_44 = value_47
                if value_44:
                    value_49 = local_t2p_l751_0ff01b33b6_7
                    value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49, True)
                    local_t2p_l755_ee96717f92_50 = value_50
                    value_52 = "schema"
                    value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                    local_t2p_l756_af3588b420_53 = value_53
                    value_55 = local_t2p_l750_a99328a5cb_5
                    local_t2p_l757_7ae637eae5_55 = value_55
                    value_57 = local_t2p_l755_ee96717f92_50
                    value_58 = local_t2p_l756_af3588b420_53
                    value_59 = local_t2p_l757_7ae637eae5_55
                    value_60 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_57, value_58, value_59, True, True)
                    value_61 = local_t2p_l757_7ae637eae5_55
                    value_62 = value_61
                    value_63 = value_62
                    value_48 = value_63
                else:
                    value_64 = local_t2p_l754_13cbea76dc_39
                    value_48 = value_64
                value_65 = value_48
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_66 = local_t2p_l752_f592c34038_12._value if not local_t2p_l752_f592c34038_12._state else local_t2p_l752_f592c34038_12.get()
                value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_66, True)
                local_t2p_l752_f592c34038_12._value = value_67
                local_t2p_l752_f592c34038_12._state = 0
                value_68 = local_t2p_l752_f592c34038_12._value if not local_t2p_l752_f592c34038_12._state else local_t2p_l752_f592c34038_12.get()
                value_69 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_68, "i", True)
                value_70 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_69, True)
                local_t2p_l758_dbb6fcd482_70 = value_70
                value_72 = local_t2p_l758_dbb6fcd482_70
                value_73 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_72, 1.0, True)
                local_t2p_l759_cb36c8a1f3_73 = value_73
                value_75 = local_t2p_l752_f592c34038_12._value if not local_t2p_l752_f592c34038_12._state else local_t2p_l752_f592c34038_12.get()
                value_76 = local_t2p_l759_cb36c8a1f3_73
                value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_75, value_76, True)
                value_78 = local_t2p_l758_dbb6fcd482_70
                value_79 = value_78
            except _Continue:
                continue
            except _Break:
                break
        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_80
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_71d1a53315 = False
def fn____npm_cache_packages_e149b34141797f1bdf_71d1a53315(state, local_t2p_l976_f1addb610b_0, local_t2p_l977_5ddcbbd744_1, local_t2p_l978_83591d0c96_2, local_t2p_l979_34bd622c05_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_71d1a53315"
    if not _by_value:
        local_t2p_l979_34bd622c05_3 = local_t2p_l979_34bd622c05_3._value if not local_t2p_l979_34bd622c05_3._state else local_t2p_l979_34bd622c05_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_71d1a53315, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_a4969f2b5aad, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e6652cdee45c, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_71d1a53315:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_71d1a53315 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "base64", False, True)
        local_t2p_l980_a8ab78fe8b_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "padding", False, True)
        local_t2p_l981_fdcc19d9fb_7 = value_7
        value_9 = local_t2p_l980_a8ab78fe8b_5
        value_10 = local_t2p_l979_34bd622c05_3
        local_t2p_l982_9f3ce3e41f_10 = value_10
        value_12 = local_t2p_l982_9f3ce3e41f_10
        value_13 = "replace"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l983_a39571ced0_15 = value_15
        value_17 = local_t2p_l982_9f3ce3e41f_10
        value_18 = local_t2p_l983_a39571ced0_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l984_4cbc439eff_19 = value_19
        value_21 = local_t2p_l984_4cbc439eff_19
        value_22 = local_t2p_l982_9f3ce3e41f_10
        value_23 = local_t2p_l983_a39571ced0_15
        value_24 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/-/g", True)
        value_25 = _Cell(value_24)
        value_26 = "+"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_25, value_28], 2)
        local_t2p_l985_b7ab385b8e_29 = _Cell(value_29)
        value_31 = local_t2p_l985_b7ab385b8e_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_32, True)
        value_34 = value_33
        local_t2p_l986_7abf4359b2_34 = value_34
        value_36 = local_t2p_l986_7abf4359b2_34
        value_37 = "replace"
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
        value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_36, value_38, True)
        local_t2p_l987_128bf4d0e4_39 = value_39
        value_41 = local_t2p_l986_7abf4359b2_34
        value_42 = local_t2p_l987_128bf4d0e4_39
        value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_41, value_42, True)
        local_t2p_l988_22dce53925_43 = value_43
        value_45 = local_t2p_l988_22dce53925_43
        value_46 = local_t2p_l986_7abf4359b2_34
        value_47 = local_t2p_l987_128bf4d0e4_39
        value_48 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/_/g", True)
        value_49 = _Cell(value_48)
        value_50 = "/"
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_49, value_52], 2)
        local_t2p_l989_7163d6439f_53 = _Cell(value_53)
        value_55 = local_t2p_l989_7163d6439f_53
        value_56 = value_55
        value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_45, value_46, value_47, value_56, True)
        value_58 = value_57
        value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_58, True)
        value_60 = local_t2p_l981_fdcc19d9fb_7
        value_61 = "="
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
        local_t2p_l990_71e5d6f3a1_62 = value_62
        value_64 = local_t2p_l990_71e5d6f3a1_62
        value_65 = "repeat"
        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
        value_67 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_64, value_66, True)
        local_t2p_l991_c63456b38a_67 = value_67
        value_69 = local_t2p_l990_71e5d6f3a1_62
        value_70 = local_t2p_l991_c63456b38a_67
        value_71 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_69, value_70, True)
        local_t2p_l992_84ffb169fd_71 = value_71
        value_73 = local_t2p_l992_84ffb169fd_71
        value_74 = local_t2p_l990_71e5d6f3a1_62
        value_75 = local_t2p_l991_c63456b38a_67
        value_76 = 4.0
        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_76,))
        value_78 = local_t2p_l980_a8ab78fe8b_5
        value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78, True)
        value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_79, "length", True)
        value_81 = 4.0
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_81,))
        value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRemainder_370981____7ca9cbac00(state, value_80, value_82, True)
        value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_77, value_83, True)
        value_85 = 4.0
        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_85,))
        value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRemainder_370981____7ca9cbac00(state, value_84, value_86, True)
        value_88 = _Cell(value_87)
        value_89 = _Vector([value_88], 1)
        local_t2p_l993_41c02d6681_89 = _Cell(value_89)
        value_91 = local_t2p_l993_41c02d6681_89
        value_92 = value_91
        value_93 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_73, value_74, value_75, value_92, True)
        value_94 = value_93
        value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_60, value_94, True)
        def value_96():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_c23430f173(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_96()
            return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_c23430f173, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_c23430f173), (state, ))
        value_97 = value_96()
        value_98 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:25353", "base64ToUint8Array", 1.0, "function base64ToUint8Array(base64) {\n    const binaryString = atob(base64);\n    const bytes = new Uint8Array(binaryString.length);\n    for (let i = 0; i < binaryString.length; i++) {\n        bytes[i] = binaryString.charCodeAt(i);\n    }\n    return bytes;\n}", True, True, value_97, True)
        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_100 = local_t2p_l980_a8ab78fe8b_5
        value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_100, True)
        value_102 = local_t2p_l981_fdcc19d9fb_7
        value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_102, True)
        value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_101, value_103, True)
        value_105 = _Cell(value_104)
        value_106 = _Vector([value_105], 1)
        local_t2p_l994_e408dcbc06_106 = _Cell(value_106)
        value_108 = local_t2p_l994_e408dcbc06_106
        value_109 = value_108
        value_110 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_98, value_99, value_109, "base64ToUint8Array", True, True)
        return value_110
        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_111
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_32c168493c = False
def fn____npm_cache_packages_e149b34141797f1bdf_32c168493c(state, local_t2p_l1094_94c0690383_0, local_t2p_l1095_baf5403672_1, local_t2p_l1096_5d05e007d6_2, local_t2p_l1097_e0f447ecb2_3, local_t2p_l1098_5d247c8d0c_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_32c168493c"
    if not _by_value:
        local_t2p_l1097_e0f447ecb2_3 = local_t2p_l1097_e0f447ecb2_3._value if not local_t2p_l1097_e0f447ecb2_3._state else local_t2p_l1097_e0f447ecb2_3.get()
        local_t2p_l1098_5d247c8d0c_4 = local_t2p_l1098_5d247c8d0c_4._value if not local_t2p_l1098_5d247c8d0c_4._state else local_t2p_l1098_5d247c8d0c_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_32c168493c, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_71a4a3d5067f, unit_7b3fe7ddb961, unit_961bc577af81, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_32c168493c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_b as unit_71a4a3d5067f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_0 as unit_961bc577af81
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_32c168493c = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
        local_t2p_l1099_8ad209721c_6 = value_6
        value_8 = local_t2p_l1097_e0f447ecb2_3
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, value_8, True)
        local_t2p_l1100_f951e1fb31_9 = value_9
        while True:
            value_11 = local_t2p_l1100_f951e1fb31_9
            value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, value_11, True)
            value_13 = value_12
            if not value_13:
                break
            try:
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
                local_t2p_l1101_34f40f1705_14 = value_14
                value_16 = local_t2p_l1101_34f40f1705_14
                value_17 = local_t2p_l1100_f951e1fb31_9
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, value_17, True)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_18, True)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "compute", False, True)
                local_t2p_l1102_f3c56e2d52_20 = value_20
                value_22 = local_t2p_l1102_f3c56e2d52_20
                value_23 = local_t2p_l1097_e0f447ecb2_3
                value_24 = local_t2p_l1101_34f40f1705_14
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24, True)
                value_26 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_23, value_25, True)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_26, True)
                value_28 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                local_t2p_l1103_a74c1398dc_28 = value_28
                value_30 = local_t2p_l1103_a74c1398dc_28
                value_31 = "defineProperty"
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_30, value_32, True)
                local_t2p_l1104_b2e9ccb814_33 = value_33
                value_35 = local_t2p_l1103_a74c1398dc_28
                value_36 = local_t2p_l1104_b2e9ccb814_33
                value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_35, value_36, True)
                local_t2p_l1105_9b84fb5548_37 = value_37
                value_39 = local_t2p_l1105_9b84fb5548_37
                value_40 = local_t2p_l1103_a74c1398dc_28
                value_41 = local_t2p_l1104_b2e9ccb814_33
                value_42 = local_t2p_l1098_5d247c8d0c_4
                value_43 = _Cell(value_42)
                value_44 = local_t2p_l1101_34f40f1705_14
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44, True)
                value_46 = _Cell(value_45)
                value_47 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l1106_9c8d00aa3c_47 = value_47
                value_49 = local_t2p_l1106_9c8d00aa3c_47
                value_50 = True
                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
                value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_49, "configurable", value_51, True)
                value_53 = local_t2p_l1106_9c8d00aa3c_47
                value_54 = True
                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_54,))
                value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_53, "enumerable", value_55, True)
                value_57 = local_t2p_l1106_9c8d00aa3c_47
                value_58 = local_t2p_l1101_34f40f1705_14
                value_59 = _Cell(value_58)
                value_60 = local_t2p_l1102_f3c56e2d52_20
                value_61 = _Cell(value_60)
                def value_62(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_1b4082fb16(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_63 = capture0._value if not capture0._state else capture0.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture1._value if not capture1._state else capture1.get()
                        value_66 = _Cell(value_65)
                        return value_62(value_64, value_66)
                    return _Function(unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_1b4082fb16, invoke, clone, state._function_code(unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_1b4082fb16), (state, capture0, capture1,))
                value_67 = value_62(value_59, value_61)
                value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 0.0, "get() {\n                return own(this, key, compute(this));\n            }", False, True, value_67, True)
                value_69 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_57, "get", value_68, True)
                value_70 = local_t2p_l1106_9c8d00aa3c_47
                value_71 = local_t2p_l1101_34f40f1705_14
                value_72 = _Cell(value_71)
                def value_73(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_4931db9d08(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_74 = capture0._value if not capture0._state else capture0.get()
                        value_75 = _Cell(value_74)
                        return value_73(value_75)
                    return _Function(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_4931db9d08, invoke, clone, state._function_code(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_4931db9d08), (state, capture0,))
                value_76 = value_73(value_72)
                value_77 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "set", 1.0, "set(value) {\n                own(this, key, value);\n            }", False, True, value_76, True)
                value_78 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_70, "set", value_77, True)
                value_79 = local_t2p_l1106_9c8d00aa3c_47
                value_80 = value_79
                value_81 = _Cell(value_80)
                value_82 = _Vector([value_43, value_46, value_81], 3)
                local_t2p_l1107_9cec19b6df_82 = _Cell(value_82)
                value_84 = local_t2p_l1107_9cec19b6df_82
                value_85 = value_84
                value_86 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_39, value_40, value_41, value_85, True)
                value_87 = value_86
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
        value_88 = local_t2p_l1098_5d247c8d0c_4
        return value_88
        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_89
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_46787451e0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_46787451e0(state, local_t2p_l1204_5d71d4aaad_0, local_t2p_l1205_51ff5ca962_1, local_t2p_l1206_497353d60a_2, local_t2p_l1207_58134b0d4f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_46787451e0"
    if not _by_value:
        local_t2p_l1207_58134b0d4f_3 = local_t2p_l1207_58134b0d4f_3._value if not local_t2p_l1207_58134b0d4f_3._state else local_t2p_l1207_58134b0d4f_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_46787451e0, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_46787451e0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_46787451e0 = True
    try:
        value_5 = local_t2p_l1207_58134b0d4f_3
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_5, True)
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = "number"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7de5b6d14c = False
def fn____npm_cache_packages_e149b34141797f1bdf_7de5b6d14c(state, local_t2p_l1529_2cdfe32e2a_0, local_t2p_l1530_bff00b1b89_1, local_t2p_l1531_b5bcb4915c_2, local_t2p_l1532_3de3f6f628_3, local_t2p_l1533_4e7cc570f9_4, local_t2p_l1534_2f0126af09_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7de5b6d14c"
    if not _by_value:
        local_t2p_l1529_2cdfe32e2a_0 = local_t2p_l1529_2cdfe32e2a_0._value if not local_t2p_l1529_2cdfe32e2a_0._state else local_t2p_l1529_2cdfe32e2a_0.get()
        local_t2p_l1530_bff00b1b89_1 = local_t2p_l1530_bff00b1b89_1._value if not local_t2p_l1530_bff00b1b89_1._state else local_t2p_l1530_bff00b1b89_1.get()
        local_t2p_l1531_b5bcb4915c_2 = local_t2p_l1531_b5bcb4915c_2._value if not local_t2p_l1531_b5bcb4915c_2._state else local_t2p_l1531_b5bcb4915c_2.get()
        local_t2p_l1532_3de3f6f628_3 = local_t2p_l1532_3de3f6f628_3._value if not local_t2p_l1532_3de3f6f628_3._state else local_t2p_l1532_3de3f6f628_3.get()
        local_t2p_l1533_4e7cc570f9_4 = local_t2p_l1533_4e7cc570f9_4._value if not local_t2p_l1533_4e7cc570f9_4._state else local_t2p_l1533_4e7cc570f9_4.get()
        local_t2p_l1534_2f0126af09_5 = local_t2p_l1534_2f0126af09_5._value if not local_t2p_l1534_2f0126af09_5._state else local_t2p_l1534_2f0126af09_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7de5b6d14c, unit_377699ecef4b, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7de5b6d14c:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7de5b6d14c = True
    try:
        value_7 = local_t2p_l1529_2cdfe32e2a_0
        value_8 = local_t2p_l1530_bff00b1b89_1
        value_9 = local_t2p_l1534_2f0126af09_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1531_b5bcb4915c_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1532_3de3f6f628_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1533_4e7cc570f9_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l1534_2f0126af09_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l1534_2f0126af09_5
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 1.0, True)
        value_22 = local_t2p_l1534_2f0126af09_5
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, 2.0, True)
        value_24 = unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_bc4c31cfa3(state, value_7, value_8, value_10, value_12, value_14, value_16, value_19, value_21, value_23, True)
        return value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2bb5780228 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2bb5780228(state, local_t2p_l1614_dc3e676bc8_0, local_t2p_l1615_5019fb7d16_1, local_t2p_l1616_53e1bde191_2, local_t2p_l1617_f1611a09e7_3, local_t2p_l1618_0b7ee226e5_4, local_t2p_l1619_815cffc3c1_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2bb5780228"
    if not _by_value:
        local_t2p_l1614_dc3e676bc8_0 = local_t2p_l1614_dc3e676bc8_0._value if not local_t2p_l1614_dc3e676bc8_0._state else local_t2p_l1614_dc3e676bc8_0.get()
        local_t2p_l1615_5019fb7d16_1 = local_t2p_l1615_5019fb7d16_1._value if not local_t2p_l1615_5019fb7d16_1._state else local_t2p_l1615_5019fb7d16_1.get()
        local_t2p_l1616_53e1bde191_2 = local_t2p_l1616_53e1bde191_2._value if not local_t2p_l1616_53e1bde191_2._state else local_t2p_l1616_53e1bde191_2.get()
        local_t2p_l1617_f1611a09e7_3 = local_t2p_l1617_f1611a09e7_3._value if not local_t2p_l1617_f1611a09e7_3._state else local_t2p_l1617_f1611a09e7_3.get()
        local_t2p_l1618_0b7ee226e5_4 = local_t2p_l1618_0b7ee226e5_4._value if not local_t2p_l1618_0b7ee226e5_4._state else local_t2p_l1618_0b7ee226e5_4.get()
        local_t2p_l1619_815cffc3c1_5 = local_t2p_l1619_815cffc3c1_5._value if not local_t2p_l1619_815cffc3c1_5._state else local_t2p_l1619_815cffc3c1_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2bb5780228, unit_51fda80c043a, unit_b64f2ca93958
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2bb5780228:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_a as unit_b64f2ca93958
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2bb5780228 = True
    try:
        value_7 = local_t2p_l1614_dc3e676bc8_0
        value_8 = local_t2p_l1615_5019fb7d16_1
        value_9 = local_t2p_l1619_815cffc3c1_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1616_53e1bde191_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1617_f1611a09e7_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1618_0b7ee226e5_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l1619_815cffc3c1_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = _Cell(value_18)
        value_20 = unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_6e9a544b27(state, value_7, value_8, value_10, value_12, value_14, value_16, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7cad2f49b8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7cad2f49b8(state, local_t2p_l1726_00abcf0e1f_0, local_t2p_l1727_5c9ab8bba3_1, local_t2p_l1728_bc9a76fea5_2, local_t2p_l1729_d5fb8267a7_3, local_t2p_l1730_05bb28ad5a_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7cad2f49b8"
    if not _by_value:
        local_t2p_l1726_00abcf0e1f_0 = local_t2p_l1726_00abcf0e1f_0._value if not local_t2p_l1726_00abcf0e1f_0._state else local_t2p_l1726_00abcf0e1f_0.get()
        local_t2p_l1727_5c9ab8bba3_1 = local_t2p_l1727_5c9ab8bba3_1._value if not local_t2p_l1727_5c9ab8bba3_1._state else local_t2p_l1727_5c9ab8bba3_1.get()
        local_t2p_l1728_bc9a76fea5_2 = local_t2p_l1728_bc9a76fea5_2._value if not local_t2p_l1728_bc9a76fea5_2._state else local_t2p_l1728_bc9a76fea5_2.get()
        local_t2p_l1729_d5fb8267a7_3 = local_t2p_l1729_d5fb8267a7_3._value if not local_t2p_l1729_d5fb8267a7_3._state else local_t2p_l1729_d5fb8267a7_3.get()
        local_t2p_l1730_05bb28ad5a_4 = local_t2p_l1730_05bb28ad5a_4._value if not local_t2p_l1730_05bb28ad5a_4._state else local_t2p_l1730_05bb28ad5a_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7cad2f49b8, unit_4412a4f85fff
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7cad2f49b8:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_c as unit_4412a4f85fff
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7cad2f49b8 = True
    try:
        value_6 = local_t2p_l1726_00abcf0e1f_0
        value_7 = local_t2p_l1730_05bb28ad5a_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1727_5c9ab8bba3_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1728_bc9a76fea5_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1729_d5fb8267a7_3
        value_14 = _Cell(value_13)
        value_15 = unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_d8e0385aab(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2b3aff39e5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2b3aff39e5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2b3aff39e5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b3aff39e5, unit_71a4a3d5067f, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b3aff39e5:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_b as unit_71a4a3d5067f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b3aff39e5 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_c90f8c4ea5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_c90f8c4ea5, invoke, clone, state._function_code(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_c90f8c4ea5), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:124", "assertNotEqual", 1.0, "function assertNotEqual(val) {\n    return val;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0c97087257 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0c97087257(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0c97087257"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c97087257, unit_73e301235121, unit_961bc577af81
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c97087257:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_0 as unit_961bc577af81
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c97087257 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_cc4762c291(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_cc4762c291, invoke, clone, state._function_code(unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_cc4762c291), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:1600", "cleanRegex", 1.0, "function cleanRegex(source) {\n    const start = source.startsWith(\"^\") ? 1 : 0;\n    const end = source.endsWith(\"$\") ? source.length - 1 : source.length;\n    return source.slice(start, end);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_75668cff14 = False
def fn____npm_cache_packages_e149b34141797f1bdf_75668cff14(state, local_t2p_l2092_76ee652a21_0, local_t2p_l2093_ff2a4a20bf_1, local_t2p_l2094_42c33c169c_2, local_t2p_l2095_3d3e3e9249_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_75668cff14"
    if not _by_value:
        local_t2p_l2092_76ee652a21_0 = local_t2p_l2092_76ee652a21_0._value if not local_t2p_l2092_76ee652a21_0._state else local_t2p_l2092_76ee652a21_0.get()
        local_t2p_l2093_ff2a4a20bf_1 = local_t2p_l2093_ff2a4a20bf_1._value if not local_t2p_l2093_ff2a4a20bf_1._state else local_t2p_l2093_ff2a4a20bf_1.get()
        local_t2p_l2095_3d3e3e9249_3 = local_t2p_l2095_3d3e3e9249_3._value if not local_t2p_l2095_3d3e3e9249_3._state else local_t2p_l2095_3d3e3e9249_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_75668cff14, unit_51fda80c043a, unit_ad57b99a2732
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_75668cff14:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_5 as unit_ad57b99a2732
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_75668cff14 = True
    try:
        value_5 = local_t2p_l2093_ff2a4a20bf_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2095_3d3e3e9249_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2092_76ee652a21_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2095_3d3e3e9249_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_7c34eecf3f(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_09b8cebdbd = False
def fn____npm_cache_packages_e149b34141797f1bdf_09b8cebdbd(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_09b8cebdbd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_09b8cebdbd, unit_73e301235121, unit_a87369164ae0
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_09b8cebdbd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_7 as unit_a87369164ae0
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_09b8cebdbd = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_74e6932584(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_74e6932584, invoke, clone, state._function_code(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_74e6932584), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:3260", "assignProp", 3.0, "function assignProp(target, prop, value) {\n    Object.defineProperty(target, prop, {\n        value,\n        writable: true,\n        enumerable: true,\n        configurable: true,\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4ee0437e89 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4ee0437e89(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4ee0437e89"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ee0437e89, unit_73e301235121, unit_a6ebd21cccb4
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ee0437e89:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ee0437e89 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_1a0b623e98(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_1a0b623e98, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_1a0b623e98), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:6815", "cloneDef", 1.0, "function cloneDef(schema) {\n    return mergeDefs(schema._zod.def);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_90f6090ddd = False
def fn____npm_cache_packages_e149b34141797f1bdf_90f6090ddd(state, local_t2p_l2100_975617c521_0, local_t2p_l2101_1e0f983156_1, local_t2p_l2102_2598e014ed_2, local_t2p_l2103_5cfb7cc800_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_90f6090ddd"
    if not _by_value:
        local_t2p_l2100_975617c521_0 = local_t2p_l2100_975617c521_0._value if not local_t2p_l2100_975617c521_0._state else local_t2p_l2100_975617c521_0.get()
        local_t2p_l2101_1e0f983156_1 = local_t2p_l2101_1e0f983156_1._value if not local_t2p_l2101_1e0f983156_1._state else local_t2p_l2101_1e0f983156_1.get()
        local_t2p_l2103_5cfb7cc800_3 = local_t2p_l2103_5cfb7cc800_3._value if not local_t2p_l2103_5cfb7cc800_3._state else local_t2p_l2103_5cfb7cc800_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_90f6090ddd, unit_51fda80c043a, unit_72f18560c671
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_90f6090ddd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_e as unit_72f18560c671
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_90f6090ddd = True
    try:
        value_5 = local_t2p_l2101_1e0f983156_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2103_5cfb7cc800_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2100_975617c521_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2103_5cfb7cc800_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2103_5cfb7cc800_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_275b223773(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_38f44debfe = False
def fn____npm_cache_packages_e149b34141797f1bdf_38f44debfe(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_38f44debfe"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_38f44debfe, unit_73e301235121, unit_8fb20d2375d2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_38f44debfe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_38f44debfe = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_c1a25b3073(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_c1a25b3073, invoke, clone, state._function_code(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_c1a25b3073), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:7029", "promiseAllObject", 1.0, "function promiseAllObject(promisesObj) {\n    const keys = Object.keys(promisesObj);\n    const promises = keys.map((key) => promisesObj[key]);\n    return Promise.all(promises).then((results) => {\n        const resolvedObj = {};\n        for (let i = 0; i < keys.length; i++) {\n            resolvedObj[keys[i]] = results[i];\n        }\n        return resolvedObj;\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_946f054cf7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_946f054cf7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_946f054cf7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_946f054cf7, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_946f054cf7:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_946f054cf7 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_01d8bf9ed3
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5a86a1f9ba = False
def fn____npm_cache_packages_e149b34141797f1bdf_5a86a1f9ba(state, local_t2p_l2200_6ccf5f0f22_0, local_t2p_l2201_f1a41e2beb_1, local_t2p_l2202_b1dbdc3107_2, local_t2p_l2203_03124d8564_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5a86a1f9ba"
    if not _by_value:
        local_t2p_l2200_6ccf5f0f22_0 = local_t2p_l2200_6ccf5f0f22_0._value if not local_t2p_l2200_6ccf5f0f22_0._state else local_t2p_l2200_6ccf5f0f22_0.get()
        local_t2p_l2201_f1a41e2beb_1 = local_t2p_l2201_f1a41e2beb_1._value if not local_t2p_l2201_f1a41e2beb_1._state else local_t2p_l2201_f1a41e2beb_1.get()
        local_t2p_l2203_03124d8564_3 = local_t2p_l2203_03124d8564_3._value if not local_t2p_l2203_03124d8564_3._state else local_t2p_l2203_03124d8564_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5a86a1f9ba, unit_51fda80c043a, unit_a87369164ae0
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5a86a1f9ba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_7 as unit_a87369164ae0
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5a86a1f9ba = True
    try:
        value_5 = local_t2p_l2201_f1a41e2beb_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2203_03124d8564_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2200_6ccf5f0f22_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2203_03124d8564_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_25283bcc67(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e771134143 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e771134143(state, local_t2p_l2208_2e513eded3_0, local_t2p_l2209_153e489c1a_1, local_t2p_l2210_b4a30a906c_2, local_t2p_l2211_88f19e068a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e771134143"
    if not _by_value:
        local_t2p_l2208_2e513eded3_0 = local_t2p_l2208_2e513eded3_0._value if not local_t2p_l2208_2e513eded3_0._state else local_t2p_l2208_2e513eded3_0.get()
        local_t2p_l2209_153e489c1a_1 = local_t2p_l2209_153e489c1a_1._value if not local_t2p_l2209_153e489c1a_1._state else local_t2p_l2209_153e489c1a_1.get()
        local_t2p_l2211_88f19e068a_3 = local_t2p_l2211_88f19e068a_3._value if not local_t2p_l2211_88f19e068a_3._state else local_t2p_l2211_88f19e068a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e771134143, unit_51fda80c043a, unit_8fb20d2375d2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e771134143:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e771134143 = True
    try:
        value_5 = local_t2p_l2209_153e489c1a_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2211_88f19e068a_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2208_2e513eded3_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2211_88f19e068a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_bb1d901522(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e42f313364 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e42f313364(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e42f313364"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e42f313364, unit_73e301235121, unit_a4969f2b5aad
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e42f313364:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e42f313364 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_0d81dea05f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_0d81dea05f, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_0d81dea05f), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:25065", "cleanEnum", 1.0, "function cleanEnum(obj) {\n    return Object.entries(obj)\n        .filter(([k, _]) => {\n        // return true if NaN, meaning it's not a number, thus a string key\n        return Number.isNaN(Number.parseInt(k, 10));\n    })\n        .map((el) => el[1]);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7e21755740 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7e21755740(state, local_t2p_l2232_404e9e3f0f_0, local_t2p_l2233_2bdeed0a57_1, local_t2p_l2234_5f94661316_2, local_t2p_l2235_c0d4f60c97_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7e21755740"
    if not _by_value:
        local_t2p_l2232_404e9e3f0f_0 = local_t2p_l2232_404e9e3f0f_0._value if not local_t2p_l2232_404e9e3f0f_0._state else local_t2p_l2232_404e9e3f0f_0.get()
        local_t2p_l2233_2bdeed0a57_1 = local_t2p_l2233_2bdeed0a57_1._value if not local_t2p_l2233_2bdeed0a57_1._state else local_t2p_l2233_2bdeed0a57_1.get()
        local_t2p_l2235_c0d4f60c97_3 = local_t2p_l2235_c0d4f60c97_3._value if not local_t2p_l2235_c0d4f60c97_3._state else local_t2p_l2235_c0d4f60c97_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e21755740, unit_51fda80c043a, unit_62b9d80a1bba
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e21755740:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_4 as unit_62b9d80a1bba
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e21755740 = True
    try:
        value_5 = local_t2p_l2233_2bdeed0a57_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2235_c0d4f60c97_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2232_404e9e3f0f_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2235_c0d4f60c97_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_87f4d4435c(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9bdb6cb2e9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9bdb6cb2e9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9bdb6cb2e9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9bdb6cb2e9, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9bdb6cb2e9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9bdb6cb2e9 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_7e21755740(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_7e21755740, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_7e21755740), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:26588", "uint8ArrayToHex", 1.0, "function uint8ArrayToHex(bytes) {\n    return Array.from(bytes)\n        .map((b) => b.toString(16).padStart(2, \"0\"))\n        .join(\"\");\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2c7df0ebc5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2c7df0ebc5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2c7df0ebc5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c7df0ebc5, unit_72f18560c671, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c7df0ebc5:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_e as unit_72f18560c671
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c7df0ebc5 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32, invoke, clone, state._function_code(unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:28206", "own", 3.0, "function own(inst, key, value, enumerable = true) {\n    Object.defineProperty(inst, key, { configurable: true, writable: true, enumerable, value });\n    return value;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b70bcdb2e1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b70bcdb2e1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b70bcdb2e1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b70bcdb2e1, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b70bcdb2e1:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b70bcdb2e1 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "installing", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
