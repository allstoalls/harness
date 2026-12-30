# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_ac9d819f34 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ac9d819f34(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ac9d819f34"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ac9d819f34, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ac9d819f34:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ac9d819f34 = True
    try:
        value_5 = local_t2p_l4_683efe3e44_3
        return value_5
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5029be4469 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5029be4469(state, local_t2p_l66_5e235f308e_0, local_t2p_l67_c324e1f797_1, local_t2p_l68_7c1e8a52bd_2, local_t2p_l69_b7c6e616fa_3, local_t2p_l70_df915044d4_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5029be4469"
    if not _by_value:
        local_t2p_l70_df915044d4_4 = local_t2p_l70_df915044d4_4._value if not local_t2p_l70_df915044d4_4._state else local_t2p_l70_df915044d4_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5029be4469, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5029be4469:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5029be4469 = True
    try:
        value_6 = local_t2p_l70_df915044d4_4
        value_7 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = "bigint"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_9, value_11, True)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            value_16 = local_t2p_l70_df915044d4_4
            local_t2p_l71_410ee583b3_16 = value_16
            value_18 = local_t2p_l71_410ee583b3_16
            value_19 = "toString"
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
            value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_18, value_20, True)
            local_t2p_l72_8a8b358134_21 = value_21
            value_23 = local_t2p_l71_410ee583b3_16
            value_24 = local_t2p_l72_8a8b358134_21
            value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_23, value_24, True)
            local_t2p_l73_0c46b7f83c_25 = value_25
            value_27 = local_t2p_l73_0c46b7f83c_25
            value_28 = local_t2p_l71_410ee583b3_16
            value_29 = local_t2p_l72_8a8b358134_21
            value_30 = _Vector([], 0)
            local_t2p_l74_dfd2936577_30 = _Cell(value_30)
            value_32 = local_t2p_l74_dfd2936577_30
            value_33 = value_32
            value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_27, value_28, value_29, value_33, True)
            value_35 = value_34
            return value_35
        else:
            pass
        value_36 = local_t2p_l70_df915044d4_4
        return value_36
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_37
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_822262b72b = False
def fn____npm_cache_packages_e149b34141797f1bdf_822262b72b(state, local_t2p_l103_c6600a5705_0, local_t2p_l104_7e36effbcb_1, local_t2p_l105_94afa48e74_2, local_t2p_l106_ce297db04e_3, local_t2p_l107_4e12ac27c8_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_822262b72b"
    if not _by_value:
        local_t2p_l106_ce297db04e_3 = local_t2p_l106_ce297db04e_3._value if not local_t2p_l106_ce297db04e_3._state else local_t2p_l106_ce297db04e_3.get()
        local_t2p_l107_4e12ac27c8_4 = local_t2p_l107_4e12ac27c8_4._value if not local_t2p_l107_4e12ac27c8_4._state else local_t2p_l107_4e12ac27c8_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_822262b72b, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_822262b72b:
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
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_822262b72b = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ratio", False, True)
        local_t2p_l108_d9cd7b3475_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "roundedRatio", False, True)
        local_t2p_l109_9cb708f1bd_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "tolerance", False, True)
        local_t2p_l110_ea352cdc7a_10 = value_10
        value_12 = local_t2p_l108_d9cd7b3475_6
        value_13 = local_t2p_l106_ce297db04e_3
        value_14 = local_t2p_l107_4e12ac27c8_4
        value_15 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDivide_370747____d7327569b1(state, value_13, value_14, True)
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_15, True)
        value_17 = local_t2p_l109_9cb708f1bd_8
        value_18 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
        local_t2p_l111_90fcc95819_18 = value_18
        value_20 = local_t2p_l111_90fcc95819_18
        value_21 = "round"
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
        value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_20, value_22, True)
        local_t2p_l112_d2555c70f0_23 = value_23
        value_25 = local_t2p_l111_90fcc95819_18
        value_26 = local_t2p_l112_d2555c70f0_23
        value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_25, value_26, True)
        local_t2p_l113_2af19f2002_27 = value_27
        value_29 = local_t2p_l113_2af19f2002_27
        value_30 = local_t2p_l111_90fcc95819_18
        value_31 = local_t2p_l112_d2555c70f0_23
        value_32 = local_t2p_l108_d9cd7b3475_6
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32, True)
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_34], 1)
        local_t2p_l114_c1b047f1d0_35 = _Cell(value_35)
        value_37 = local_t2p_l114_c1b047f1d0_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_29, value_30, value_31, value_38, True)
        value_40 = value_39
        value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_40, True)
        value_42 = local_t2p_l110_ea352cdc7a_10
        value_43 = 4.0
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_43,))
        value_45 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_45, "EPSILON", True)
        value_47 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_44, value_46, True)
        value_48 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
        local_t2p_l115_7d3eede67d_48 = value_48
        value_50 = local_t2p_l115_7d3eede67d_48
        value_51 = "max"
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_50, value_52, True)
        local_t2p_l116_1b5eaeac14_53 = value_53
        value_55 = local_t2p_l115_7d3eede67d_48
        value_56 = local_t2p_l116_1b5eaeac14_53
        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_55, value_56, True)
        local_t2p_l117_eddef7ff3e_57 = value_57
        value_59 = local_t2p_l117_eddef7ff3e_57
        value_60 = local_t2p_l115_7d3eede67d_48
        value_61 = local_t2p_l116_1b5eaeac14_53
        value_62 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
        local_t2p_l118_0f6ac37989_62 = value_62
        value_64 = local_t2p_l118_0f6ac37989_62
        value_65 = "abs"
        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
        value_67 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_64, value_66, True)
        local_t2p_l119_ee62bc8e3f_67 = value_67
        value_69 = local_t2p_l118_0f6ac37989_62
        value_70 = local_t2p_l119_ee62bc8e3f_67
        value_71 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_69, value_70, True)
        local_t2p_l120_83e9545801_71 = value_71
        value_73 = local_t2p_l120_83e9545801_71
        value_74 = local_t2p_l118_0f6ac37989_62
        value_75 = local_t2p_l119_ee62bc8e3f_67
        value_76 = local_t2p_l108_d9cd7b3475_6
        value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76, True)
        value_78 = _Cell(value_77)
        value_79 = _Vector([value_78], 1)
        local_t2p_l121_e79894b9e9_79 = _Cell(value_79)
        value_81 = local_t2p_l121_e79894b9e9_79
        value_82 = value_81
        value_83 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_73, value_74, value_75, value_82, True)
        value_84 = value_83
        value_85 = _Cell(value_84)
        value_86 = 1.0
        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_86,))
        value_88 = _Cell(value_87)
        value_89 = _Vector([value_85, value_88], 2)
        local_t2p_l122_6062ad4e09_89 = _Cell(value_89)
        value_91 = local_t2p_l122_6062ad4e09_89
        value_92 = value_91
        value_93 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_59, value_60, value_61, value_92, True)
        value_94 = value_93
        value_95 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_47, value_94, True)
        value_96 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_42, value_95, True)
        value_97 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Math", True, True)
        local_t2p_l123_b768544202_97 = value_97
        value_99 = local_t2p_l123_b768544202_97
        value_100 = "abs"
        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
        value_102 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_99, value_101, True)
        local_t2p_l124_90f030d837_102 = value_102
        value_104 = local_t2p_l123_b768544202_97
        value_105 = local_t2p_l124_90f030d837_102
        value_106 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_104, value_105, True)
        local_t2p_l125_dfc203f750_106 = value_106
        value_108 = local_t2p_l125_dfc203f750_106
        value_109 = local_t2p_l123_b768544202_97
        value_110 = local_t2p_l124_90f030d837_102
        value_111 = local_t2p_l108_d9cd7b3475_6
        value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_111, True)
        value_113 = local_t2p_l109_9cb708f1bd_8
        value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113, True)
        value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_112, value_114, True)
        value_116 = _Cell(value_115)
        value_117 = _Vector([value_116], 1)
        local_t2p_l126_a538c967b7_117 = _Cell(value_117)
        value_119 = local_t2p_l126_a538c967b7_117
        value_120 = value_119
        value_121 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_108, value_109, value_110, value_120, True)
        value_122 = value_121
        value_123 = local_t2p_l110_ea352cdc7a_10
        value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_123, True)
        value_125 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_122, value_124, "Lt", True)
        value_126 = value_125
        value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_126,))
        value_128 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_127, True)
        if value_128:
            value_129 = 0.0
            value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_129,))
            return value_130
        else:
            pass
        value_131 = local_t2p_l108_d9cd7b3475_6
        value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_131, True)
        value_133 = local_t2p_l109_9cb708f1bd_8
        value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_133, True)
        value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSubtract_370274____164f16eac9(state, value_132, value_134, True)
        return value_135
        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_136
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_09b1cf052b = False
def fn____npm_cache_packages_e149b34141797f1bdf_09b1cf052b(state, local_t2p_l395_a63f6b0a08_0, local_t2p_l396_9ca710b6bd_1, local_t2p_l397_42544d1d8d_2, local_t2p_l398_6356d2a8f4_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_09b1cf052b"
    if not _by_value:
        local_t2p_l398_6356d2a8f4_3 = local_t2p_l398_6356d2a8f4_3._value if not local_t2p_l398_6356d2a8f4_3._state else local_t2p_l398_6356d2a8f4_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_09b1cf052b, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_09b1cf052b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_09b1cf052b = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "keyCount", True, True)
        local_t2p_l399_3667e9a70a_5 = value_5
        value_7 = local_t2p_l399_3667e9a70a_5
        value_8 = 0.0
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_8,))
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_9, True)
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
        local_t2p_l400_502dc902b0_11 = value_11
        value_13 = local_t2p_l398_6356d2a8f4_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, value_13, True)
        local_t2p_l401_708029a851_14 = value_14
        while True:
            value_16 = local_t2p_l401_708029a851_14
            value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, value_16, True)
            value_18 = value_17
            if not value_18:
                break
            try:
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
                local_t2p_l402_f15f260e94_19 = value_19
                value_21 = local_t2p_l402_f15f260e94_19
                value_22 = local_t2p_l401_708029a851_14
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, value_22, True)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_23, True)
                value_25 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "prototype", True)
                value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, "hasOwnProperty", True)
                local_t2p_l403_6b35d8057f_27 = value_27
                value_29 = local_t2p_l403_6b35d8057f_27
                value_30 = "call"
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
                local_t2p_l404_5f22ac6c13_32 = value_32
                value_34 = local_t2p_l403_6b35d8057f_27
                value_35 = local_t2p_l404_5f22ac6c13_32
                value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
                local_t2p_l405_1e5446f27f_36 = value_36
                value_38 = local_t2p_l405_1e5446f27f_36
                value_39 = local_t2p_l403_6b35d8057f_27
                value_40 = local_t2p_l404_5f22ac6c13_32
                value_41 = local_t2p_l398_6356d2a8f4_3
                value_42 = _Cell(value_41)
                value_43 = local_t2p_l402_f15f260e94_19
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_43, True)
                value_45 = _Cell(value_44)
                value_46 = _Vector([value_42, value_45], 2)
                local_t2p_l406_d8306e591d_46 = _Cell(value_46)
                value_48 = local_t2p_l406_d8306e591d_46
                value_49 = value_48
                value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_49, True)
                value_51 = value_50
                value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_51, True)
                if value_52:
                    value_53 = local_t2p_l399_3667e9a70a_5
                    value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_53, "keyCount", True)
                    value_55 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_54, True)
                    local_t2p_l407_abe4c55afc_55 = value_55
                    value_57 = local_t2p_l407_abe4c55afc_55
                    value_58 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_57, 1.0, True)
                    local_t2p_l408_0278637f05_58 = value_58
                    value_60 = local_t2p_l399_3667e9a70a_5
                    value_61 = local_t2p_l408_0278637f05_58
                    value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_60, value_61, True)
                    value_63 = local_t2p_l407_abe4c55afc_55
                    value_64 = value_63
                else:
                    pass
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
        value_65 = local_t2p_l399_3667e9a70a_5
        value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65, True)
        return value_66
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_67
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6b9eeb727f = False
def fn____npm_cache_packages_e149b34141797f1bdf_6b9eeb727f(state, local_t2p_l491_126243e8fb_0, local_t2p_l492_e3178678e3_1, local_t2p_l493_fa8f39ed4f_2, local_t2p_l494_ab787e6efb_3, local_t2p_l495_67f356c5ec_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6b9eeb727f"
    if not _by_value:
        local_t2p_l494_ab787e6efb_3 = local_t2p_l494_ab787e6efb_3._value if not local_t2p_l494_ab787e6efb_3._state else local_t2p_l494_ab787e6efb_3.get()
        local_t2p_l495_67f356c5ec_4 = local_t2p_l495_67f356c5ec_4._value if not local_t2p_l495_67f356c5ec_4._state else local_t2p_l495_67f356c5ec_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6b9eeb727f, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_a6ebd21cccb4, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6b9eeb727f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6b9eeb727f = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "raw", False, True)
        local_t2p_l496_5b2a6fdfe1_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "keys", False, True)
        local_t2p_l497_ae6655a79d_8 = value_8
        value_10 = local_t2p_l496_5b2a6fdfe1_6
        def value_11():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_11()
            return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295), (state, ))
        value_12 = value_11()
        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:4232", "sourceShape", 1.0, "function sourceShape(schema) {\n    return rawShape(schema._zod.def) ?? schema._zod.def.shape;\n}", True, True, value_12, True)
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = local_t2p_l494_ab787e6efb_3
        value_16 = _Cell(value_15)
        value_17 = _Vector([value_16], 1)
        local_t2p_l498_469f77a78e_17 = _Cell(value_17)
        value_19 = local_t2p_l498_469f77a78e_17
        value_20 = value_19
        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_13, value_14, value_20, "sourceShape", True, True)
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_21, True)
        value_23 = local_t2p_l497_ae6655a79d_8
        value_24 = _Vector([], 0)
        local_t2p_l499_e1383f4d52_24 = _Cell(value_24)
        value_26 = local_t2p_l499_e1383f4d52_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_27, True)
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_23, value_28, True)
        value_30 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l500_93817ce5d7_30 = value_30
        value_32 = local_t2p_l500_93817ce5d7_30
        value_33 = "ownKeys"
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
        value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_32, value_34, True)
        local_t2p_l501_1fb8749e80_35 = value_35
        value_37 = local_t2p_l500_93817ce5d7_30
        value_38 = local_t2p_l501_1fb8749e80_35
        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_37, value_38, True)
        local_t2p_l502_99e128b1e4_39 = value_39
        value_41 = local_t2p_l502_99e128b1e4_39
        value_42 = local_t2p_l500_93817ce5d7_30
        value_43 = local_t2p_l501_1fb8749e80_35
        value_44 = local_t2p_l495_67f356c5ec_4
        value_45 = _Cell(value_44)
        value_46 = _Vector([value_45], 1)
        local_t2p_l503_ed16e6bea3_46 = _Cell(value_46)
        value_48 = local_t2p_l503_ed16e6bea3_46
        value_49 = value_48
        value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_41, value_42, value_43, value_49, True)
        value_51 = value_50
        value_52 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_51, True)
        local_t2p_l504_6040cb87d3_52 = value_52
        value_54 = local_t2p_l504_6040cb87d3_52
        value_55 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_54, 0.0, True)
        local_t2p_l505_c54c4e8bce_55 = value_55
        value_57 = None
        try:
            try:
                while True:
                    value_59 = local_t2p_l505_c54c4e8bce_55
                    value_60 = value_59 >= 0.0
                    value_61 = value_60
                    if not value_61:
                        break
                    try:
                        def value_62():
                            nonlocal local_t2p_l494_ab787e6efb_3, local_t2p_l495_67f356c5ec_4, local_t2p_l505_c54c4e8bce_55
                            value_63 = local_t2p_l504_6040cb87d3_52
                            value_64 = local_t2p_l505_c54c4e8bce_55
                            value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_63, value_64, True)
                            local_t2p_l506_edb8dfdf9f_65 = value_65
                            value_67 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                            local_t2p_l507_974132fc1e_67 = value_67
                            value_69 = local_t2p_l507_974132fc1e_67
                            value_70 = "getOwnPropertyDescriptor"
                            value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
                            value_72 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_69, value_71, True)
                            local_t2p_l508_c00033ee7a_72 = value_72
                            value_74 = local_t2p_l507_974132fc1e_67
                            value_75 = local_t2p_l508_c00033ee7a_72
                            value_76 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_74, value_75, True)
                            local_t2p_l509_30ff9f5cf5_76 = value_76
                            value_78 = local_t2p_l509_30ff9f5cf5_76
                            value_79 = local_t2p_l507_974132fc1e_67
                            value_80 = local_t2p_l508_c00033ee7a_72
                            value_81 = local_t2p_l496_5b2a6fdfe1_6
                            value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81, True)
                            value_83 = _Cell(value_82)
                            value_84 = local_t2p_l506_edb8dfdf9f_65
                            value_85 = _Cell(value_84)
                            value_86 = _Vector([value_83, value_85], 2)
                            local_t2p_l510_f728cb540b_86 = _Cell(value_86)
                            value_88 = local_t2p_l510_f728cb540b_86
                            value_89 = value_88
                            value_90 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_78, value_79, value_80, value_89, True)
                            value_91 = value_90
                            local_t2p_l511_fda375da5f_91 = value_91
                            value_93 = local_t2p_l511_fda375da5f_91
                            value_94 = value_93.tag
                            value_95 = value_94 == 0
                            value_96 = value_95
                            if not value_95:
                                value_97 = local_t2p_l511_fda375da5f_91
                                value_98 = value_97.tag
                                value_99 = value_98 == 1
                                value_96 = value_99
                            if value_96:
                                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_100 = value_101
                            else:
                                value_102 = local_t2p_l511_fda375da5f_91
                                value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_102, "enumerable", True)
                                value_100 = value_103
                            value_104 = value_100
                            value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_104, True)
                            value_106 = not (value_105)
                            value_107 = value_106
                            value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_107,))
                            value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_108, True)
                            if value_109:
                                value_110 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
                                value_111 = "Unrecognized key: \""
                                value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
                                value_113 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "String", True, True)
                                value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_115 = local_t2p_l506_edb8dfdf9f_65
                                value_116 = _Cell(value_115)
                                value_117 = _Vector([value_116], 1)
                                local_t2p_l512_06d1e42187_117 = _Cell(value_117)
                                value_119 = local_t2p_l512_06d1e42187_117
                                value_120 = value_119
                                value_121 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_113, value_114, value_120, "String", True, True)
                                value_122 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_121, True)
                                value_123 = "\""
                                value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_123,))
                                value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_122, value_124, True)
                                value_126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_112, value_125, True)
                                value_127 = _Cell(value_126)
                                value_128 = _Vector([value_127], 1)
                                local_t2p_l513_e75f8ec5d5_128 = _Cell(value_128)
                                value_130 = local_t2p_l513_e75f8ec5d5_128
                                value_131 = value_130
                                value_132 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_110, value_131, True)
                                raise _Thrown("_exception_e18b50ad06c684", value_132, True)
                            else:
                                pass
                            value_133 = local_t2p_l495_67f356c5ec_4
                            value_134 = local_t2p_l506_edb8dfdf9f_65
                            value_135 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_133, value_134, True)
                            value_136 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_135, True)
                            if value_136:
                                value_137 = local_t2p_l497_ae6655a79d_8
                                value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_137, True)
                                local_t2p_l514_a1b60fd3d9_138 = value_138
                                value_140 = local_t2p_l514_a1b60fd3d9_138
                                value_141 = "push"
                                value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
                                value_143 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_140, value_142, True)
                                local_t2p_l515_5a7553e71f_143 = value_143
                                value_145 = local_t2p_l514_a1b60fd3d9_138
                                value_146 = local_t2p_l515_5a7553e71f_143
                                value_147 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_145, value_146, True)
                                local_t2p_l516_ae30b01bc5_147 = value_147
                                value_149 = local_t2p_l516_ae30b01bc5_147
                                value_150 = local_t2p_l514_a1b60fd3d9_138
                                value_151 = local_t2p_l515_5a7553e71f_143
                                value_152 = local_t2p_l506_edb8dfdf9f_65
                                value_153 = _Cell(value_152)
                                value_154 = _Vector([value_153], 1)
                                local_t2p_l517_0d317d136f_154 = _Cell(value_154)
                                value_156 = local_t2p_l517_0d317d136f_154
                                value_157 = value_156
                                value_158 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_149, value_150, value_151, value_157, True)
                                value_159 = value_158
                            else:
                                pass
                        value_62()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_160():
                            nonlocal local_t2p_l494_ab787e6efb_3, local_t2p_l495_67f356c5ec_4, local_t2p_l505_c54c4e8bce_55
                            value_161 = local_t2p_l504_6040cb87d3_52
                            value_162 = local_t2p_l505_c54c4e8bce_55
                            value_163 = value_162 + 1.0
                            value_164 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_161, value_163, True)
                            local_t2p_l505_c54c4e8bce_55 = value_164
                        value_160()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_58:
                if value_58.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l518_0660c091ee_164 = _Cell(value_58.value)
                    value_166 = None
                    try:
                        try:
                            def value_168():
                                nonlocal local_t2p_l494_ab787e6efb_3, local_t2p_l495_67f356c5ec_4, local_t2p_l505_c54c4e8bce_55
                                value_169 = local_t2p_l504_6040cb87d3_52
                                value_170 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_169, True)
                            value_168()
                        except _Thrown as value_167:
                            if value_167.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l519_8cffd8b1b1_170 = _Cell(value_167.value)
                            else:
                                raise
                    except BaseException as value_167:
                        value_166 = value_167
                    if not isinstance(value_166, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_166):
                                pass
                        except BaseException as value_167:
                            value_166 = value_167
                    if value_166 is not None:
                        raise value_166
                    value_172 = local_t2p_l518_0660c091ee_164._value if not local_t2p_l518_0660c091ee_164._state else local_t2p_l518_0660c091ee_164.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_172, True)
                else:
                    raise
        except BaseException as value_58:
            value_57 = value_58
        if not isinstance(value_57, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_57):
                    value_173 = local_t2p_l504_6040cb87d3_52
                    value_174 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_173, True)
            except BaseException as value_58:
                value_57 = value_58
        if value_57 is not None:
            raise value_57
        value_175 = local_t2p_l497_ae6655a79d_8
        value_176 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_175, True)
        raise _Return(value_176)
        value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_177)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2327992b0e = False
def fn____npm_cache_packages_e149b34141797f1bdf_2327992b0e(state, local_t2p_l905_9650a0a178_0, local_t2p_l906_90092b2cc7_1, local_t2p_l907_a3437a993c_2, local_t2p_l908_7db36b2428_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2327992b0e"
    if not _by_value:
        local_t2p_l908_7db36b2428_3 = local_t2p_l908_7db36b2428_3._value if not local_t2p_l908_7db36b2428_3._state else local_t2p_l908_7db36b2428_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2327992b0e, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2327992b0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2327992b0e = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "iss", False, True)
        local_t2p_l909_909fbe256a_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "input", False, True)
        local_t2p_l910_a5cac83124_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "inst", False, True)
        local_t2p_l911_219720eed0_9 = value_9
        value_11 = local_t2p_l908_7db36b2428_3
        value_12 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_11, True)
        local_t2p_l912_0f23a44815_12 = value_12
        value_14 = local_t2p_l909_909fbe256a_5
        local_t2p_l913_fad8ad5d81_14 = _Cell(None, False)
        value_16 = None
        try:
            try:
                value_18 = local_t2p_l912_0f23a44815_12
                value_19 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_18, 0.0, True)
                local_t2p_l913_fad8ad5d81_14._value = value_19
                local_t2p_l913_fad8ad5d81_14._state = 0
            except _Thrown as value_17:
                if value_17.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l914_cc39e8f058_19 = _Cell(value_17.value)
                    value_21 = None
                    try:
                        try:
                            def value_23():
                                nonlocal local_t2p_l908_7db36b2428_3
                                value_24 = None
                                try:
                                    try:
                                        value_26 = local_t2p_l912_0f23a44815_12
                                        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_26, True)
                                    except _Thrown as value_25:
                                        if value_25.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l915_8f4ac80bf9_27 = _Cell(value_25.value)
                                        else:
                                            raise
                                except BaseException as value_25:
                                    value_24 = value_25
                                if not isinstance(value_24, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_24):
                                            pass
                                    except BaseException as value_25:
                                        value_24 = value_25
                                if value_24 is not None:
                                    raise value_24
                            value_23()
                        except _Thrown as value_22:
                            if value_22.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l916_39a91f0ae6_28 = _Cell(value_22.value)
                            else:
                                raise
                    except BaseException as value_22:
                        value_21 = value_22
                    if not isinstance(value_21, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_21):
                                pass
                        except BaseException as value_22:
                            value_21 = value_22
                    if value_21 is not None:
                        raise value_21
                    value_30 = local_t2p_l914_cc39e8f058_19._value if not local_t2p_l914_cc39e8f058_19._state else local_t2p_l914_cc39e8f058_19.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_30, True)
                else:
                    raise
        except BaseException as value_17:
            value_16 = value_17
        if not isinstance(value_16, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_16):
                    pass
            except BaseException as value_17:
                value_16 = value_17
        if value_16 is not None:
            raise value_16
        value_31 = local_t2p_l913_fad8ad5d81_14._value if not local_t2p_l913_fad8ad5d81_14._state else local_t2p_l913_fad8ad5d81_14.get()
        value_32 = value_31
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_32, True)
        value_34 = local_t2p_l910_a5cac83124_7
        local_t2p_l917_2f1829726b_34 = _Cell(None, False)
        value_36 = None
        try:
            try:
                value_38 = local_t2p_l912_0f23a44815_12
                value_39 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_38, 1.0, True)
                local_t2p_l917_2f1829726b_34._value = value_39
                local_t2p_l917_2f1829726b_34._state = 0
            except _Thrown as value_37:
                if value_37.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l918_0317907e44_39 = _Cell(value_37.value)
                    value_41 = None
                    try:
                        try:
                            def value_43():
                                nonlocal local_t2p_l908_7db36b2428_3
                                value_44 = None
                                try:
                                    try:
                                        value_46 = local_t2p_l912_0f23a44815_12
                                        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_46, True)
                                    except _Thrown as value_45:
                                        if value_45.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l919_656cf0cafa_47 = _Cell(value_45.value)
                                        else:
                                            raise
                                except BaseException as value_45:
                                    value_44 = value_45
                                if not isinstance(value_44, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_44):
                                            pass
                                    except BaseException as value_45:
                                        value_44 = value_45
                                if value_44 is not None:
                                    raise value_44
                            value_43()
                        except _Thrown as value_42:
                            if value_42.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l920_69fd72e8f7_48 = _Cell(value_42.value)
                            else:
                                raise
                    except BaseException as value_42:
                        value_41 = value_42
                    if not isinstance(value_41, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_41):
                                pass
                        except BaseException as value_42:
                            value_41 = value_42
                    if value_41 is not None:
                        raise value_41
                    value_50 = local_t2p_l918_0317907e44_39._value if not local_t2p_l918_0317907e44_39._state else local_t2p_l918_0317907e44_39.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_50, True)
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
        value_51 = local_t2p_l917_2f1829726b_34._value if not local_t2p_l917_2f1829726b_34._state else local_t2p_l917_2f1829726b_34.get()
        value_52 = value_51
        value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_34, value_52, True)
        value_54 = local_t2p_l911_219720eed0_9
        local_t2p_l921_7b8cf40a5a_54 = _Cell(None, False)
        value_56 = None
        try:
            try:
                value_58 = local_t2p_l912_0f23a44815_12
                value_59 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_58, 2.0, True)
                local_t2p_l921_7b8cf40a5a_54._value = value_59
                local_t2p_l921_7b8cf40a5a_54._state = 0
            except _Thrown as value_57:
                if value_57.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l922_ec6882db8b_59 = _Cell(value_57.value)
                    value_61 = None
                    try:
                        try:
                            def value_63():
                                nonlocal local_t2p_l908_7db36b2428_3
                                value_64 = None
                                try:
                                    try:
                                        value_66 = local_t2p_l912_0f23a44815_12
                                        value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_66, True)
                                    except _Thrown as value_65:
                                        if value_65.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l923_8eaca52f49_67 = _Cell(value_65.value)
                                        else:
                                            raise
                                except BaseException as value_65:
                                    value_64 = value_65
                                if not isinstance(value_64, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_64):
                                            pass
                                    except BaseException as value_65:
                                        value_64 = value_65
                                if value_64 is not None:
                                    raise value_64
                            value_63()
                        except _Thrown as value_62:
                            if value_62.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l924_90476d8159_68 = _Cell(value_62.value)
                            else:
                                raise
                    except BaseException as value_62:
                        value_61 = value_62
                    if not isinstance(value_61, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_61):
                                pass
                        except BaseException as value_62:
                            value_61 = value_62
                    if value_61 is not None:
                        raise value_61
                    value_70 = local_t2p_l922_ec6882db8b_59._value if not local_t2p_l922_ec6882db8b_59._state else local_t2p_l922_ec6882db8b_59.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_70, True)
                else:
                    raise
        except BaseException as value_57:
            value_56 = value_57
        if not isinstance(value_56, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_56):
                    pass
            except BaseException as value_57:
                value_56 = value_57
        if value_56 is not None:
            raise value_56
        value_71 = local_t2p_l921_7b8cf40a5a_54._value if not local_t2p_l921_7b8cf40a5a_54._state else local_t2p_l921_7b8cf40a5a_54.get()
        value_72 = value_71
        value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_54, value_72, True)
        value_74 = local_t2p_l912_0f23a44815_12
        value_75 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_74, 3.0, True)
        value_76 = local_t2p_l909_909fbe256a_5
        value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76, True)
        value_78 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_77, True)
        value_79 = value_78
        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
        value_81 = "string"
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
        value_83 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_80, value_82, True)
        value_84 = value_83
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_84,))
        value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_85, True)
        if value_86:
            value_87 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l925_62f5dd8f2e_87 = value_87
            value_89 = local_t2p_l925_62f5dd8f2e_87
            value_90 = local_t2p_l909_909fbe256a_5
            value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_90, True)
            value_92 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_89, "message", value_91, True)
            value_93 = local_t2p_l925_62f5dd8f2e_87
            value_94 = "custom"
            value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
            value_96 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_93, "code", value_95, True)
            value_97 = local_t2p_l925_62f5dd8f2e_87
            value_98 = local_t2p_l910_a5cac83124_7
            value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98, True)
            value_100 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_97, "input", value_99, True)
            value_101 = local_t2p_l925_62f5dd8f2e_87
            value_102 = local_t2p_l911_219720eed0_9
            value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_102, True)
            value_104 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_101, "inst", value_103, True)
            value_105 = local_t2p_l925_62f5dd8f2e_87
            value_106 = value_105
            raise _Return(value_106)
        else:
            pass
        value_107 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l926_b296909323_107 = value_107
        value_109 = local_t2p_l926_b296909323_107
        value_110 = local_t2p_l909_909fbe256a_5
        value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_110, True)
        value_112 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_109, value_111, True)
        value_113 = local_t2p_l926_b296909323_107
        value_114 = value_113
        raise _Return(value_114)
        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_115)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4c80acc405 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4c80acc405(state, local_t2p_l1751_5e65aafe8c_0, local_t2p_l1752_a379a55461_1, local_t2p_l1753_86c471d44f_2, local_t2p_l1754_c6fa8987d4_3, local_t2p_l1755_fd2098fd46_4, local_t2p_l1756_25fbec2ec3_5, local_t2p_l1757_1d9acc1885_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4c80acc405"
    if not _by_value:
        local_t2p_l1751_5e65aafe8c_0 = local_t2p_l1751_5e65aafe8c_0._value if not local_t2p_l1751_5e65aafe8c_0._state else local_t2p_l1751_5e65aafe8c_0.get()
        local_t2p_l1752_a379a55461_1 = local_t2p_l1752_a379a55461_1._value if not local_t2p_l1752_a379a55461_1._state else local_t2p_l1752_a379a55461_1.get()
        local_t2p_l1756_25fbec2ec3_5 = local_t2p_l1756_25fbec2ec3_5._value if not local_t2p_l1756_25fbec2ec3_5._state else local_t2p_l1756_25fbec2ec3_5.get()
        local_t2p_l1757_1d9acc1885_6 = local_t2p_l1757_1d9acc1885_6._value if not local_t2p_l1757_1d9acc1885_6._state else local_t2p_l1757_1d9acc1885_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4c80acc405, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4c80acc405:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4c80acc405 = True
    try:
        value_8 = local_t2p_l1752_a379a55461_1
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        local_t2p_l1758_fe53652931_9 = value_9
        value_11 = local_t2p_l1758_fe53652931_9
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_12:
            value_14 = local_t2p_l1752_a379a55461_1
            value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_14, True)
            local_t2p_l1759_d77ab98d2b_15 = value_15
            value_17 = local_t2p_l1759_d77ab98d2b_15
            value_18 = "has"
            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
            value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_17, value_19, True)
            local_t2p_l1760_a56754c5c5_20 = value_20
            value_22 = local_t2p_l1759_d77ab98d2b_15
            value_23 = local_t2p_l1760_a56754c5c5_20
            value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_22, value_23, True)
            local_t2p_l1761_226bbb179e_24 = value_24
            value_26 = local_t2p_l1761_226bbb179e_24
            value_27 = local_t2p_l1759_d77ab98d2b_15
            value_28 = local_t2p_l1760_a56754c5c5_20
            value_29 = local_t2p_l1757_1d9acc1885_6
            value_30 = _Cell(value_29)
            value_31 = _Vector([value_30], 1)
            local_t2p_l1762_7b5c061821_31 = _Cell(value_31)
            value_33 = local_t2p_l1762_7b5c061821_31
            value_34 = value_33
            value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_26, value_27, value_28, value_34, True)
            value_36 = value_35
            value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36, True)
            value_38 = not (value_37)
            value_39 = value_38
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
            value_13 = value_40
        else:
            value_41 = local_t2p_l1758_fe53652931_9
            value_13 = value_41
        value_42 = value_13
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_42, True)
        if value_43:
            value_45 = local_t2p_l1756_25fbec2ec3_5
            value_44 = value_45
        else:
            value_46 = local_t2p_l1751_5e65aafe8c_0
            value_47 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l1763_196a0fa073_47 = value_47
            value_49 = local_t2p_l1763_196a0fa073_47
            value_50 = "nonoptional"
            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
            value_52 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_49, "type", value_51, True)
            value_53 = local_t2p_l1763_196a0fa073_47
            value_54 = local_t2p_l1756_25fbec2ec3_5
            value_55 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_53, "innerType", value_54, True)
            value_56 = local_t2p_l1763_196a0fa073_47
            value_57 = value_56
            value_58 = _Cell(value_57)
            value_59 = _Vector([value_58], 1)
            local_t2p_l1764_761977bbe0_59 = _Cell(value_59)
            value_61 = local_t2p_l1764_761977bbe0_59
            value_62 = value_61
            value_63 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_46, value_62, True)
            value_44 = value_63
        return value_44
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4d174503dd = False
def fn____npm_cache_packages_e149b34141797f1bdf_4d174503dd(state, local_t2p_l1976_c970d5e38d_0, local_t2p_l1977_65456ad143_1, local_t2p_l1978_833417d2ba_2, local_t2p_l1979_35e71cff7b_3, local_t2p_l1980_83959ea4b5_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4d174503dd"
    if not _by_value:
        local_t2p_l1976_c970d5e38d_0 = local_t2p_l1976_c970d5e38d_0._value if not local_t2p_l1976_c970d5e38d_0._state else local_t2p_l1976_c970d5e38d_0.get()
        local_t2p_l1977_65456ad143_1 = local_t2p_l1977_65456ad143_1._value if not local_t2p_l1977_65456ad143_1._state else local_t2p_l1977_65456ad143_1.get()
        local_t2p_l1978_833417d2ba_2 = local_t2p_l1978_833417d2ba_2._value if not local_t2p_l1978_833417d2ba_2._state else local_t2p_l1978_833417d2ba_2.get()
        local_t2p_l1979_35e71cff7b_3 = local_t2p_l1979_35e71cff7b_3._value if not local_t2p_l1979_35e71cff7b_3._state else local_t2p_l1979_35e71cff7b_3.get()
        local_t2p_l1980_83959ea4b5_4 = local_t2p_l1980_83959ea4b5_4._value if not local_t2p_l1980_83959ea4b5_4._state else local_t2p_l1980_83959ea4b5_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d174503dd, unit_51fda80c043a, unit_eff2fff6b687
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d174503dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_8 as unit_eff2fff6b687
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d174503dd = True
    try:
        value_6 = local_t2p_l1976_c970d5e38d_0
        value_7 = local_t2p_l1980_83959ea4b5_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1977_65456ad143_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1978_833417d2ba_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1979_35e71cff7b_3
        value_14 = local_t2p_l1980_83959ea4b5_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_7ffa503aa3(state, value_6, value_8, value_10, value_12, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_73194cdc3d = False
def fn____npm_cache_packages_e149b34141797f1bdf_73194cdc3d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_73194cdc3d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_73194cdc3d, unit_377699ecef4b, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_73194cdc3d:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_73194cdc3d = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_b910e5ffe3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_b910e5ffe3, invoke, clone, state._function_code(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_b910e5ffe3), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:20050", "prefixIssues", 2.0, "function prefixIssues(path, issues) {\n    return issues.map((iss) => {\n        var _a;\n        (_a = iss).path ?? (_a.path = []);\n        iss.path.unshift(path);\n        return iss;\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_12025114ee = False
def fn____npm_cache_packages_e149b34141797f1bdf_12025114ee(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_12025114ee"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_12025114ee, unit_62b9d80a1bba, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_12025114ee:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_4 as unit_62b9d80a1bba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_12025114ee = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_05d2ee027a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_05d2ee027a, invoke, clone, state._function_code(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_05d2ee027a), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:20779", "sizeCaps", 1.0, "function sizeCaps(defChecks) {\n    const caps = [];\n    for (const ch of defChecks ?? []) {\n        const d = ch._zod.def;\n        // a later check may rewrite the value\n        if (!/_(length|size)$|_equals$/.test(d.check))\n            break;\n        const max = d.maximum ?? d.length ?? d.size;\n        if (max >= 0)\n            caps.push([max, ch]);\n    }\n    return caps;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bba147a601 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bba147a601(state, local_t2p_l2192_5d1ef80db9_0, local_t2p_l2193_ac1846a32d_1, local_t2p_l2194_af407fae4f_2, local_t2p_l2195_c3c4fc91dd_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bba147a601"
    if not _by_value:
        local_t2p_l2192_5d1ef80db9_0 = local_t2p_l2192_5d1ef80db9_0._value if not local_t2p_l2192_5d1ef80db9_0._state else local_t2p_l2192_5d1ef80db9_0.get()
        local_t2p_l2193_ac1846a32d_1 = local_t2p_l2193_ac1846a32d_1._value if not local_t2p_l2193_ac1846a32d_1._state else local_t2p_l2193_ac1846a32d_1.get()
        local_t2p_l2195_c3c4fc91dd_3 = local_t2p_l2195_c3c4fc91dd_3._value if not local_t2p_l2195_c3c4fc91dd_3._state else local_t2p_l2195_c3c4fc91dd_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bba147a601, unit_51fda80c043a, unit_d0e6c0871e2b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bba147a601:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_d as unit_d0e6c0871e2b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bba147a601 = True
    try:
        value_5 = local_t2p_l2193_ac1846a32d_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2195_c3c4fc91dd_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2192_5d1ef80db9_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2195_c3c4fc91dd_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2195_c3c4fc91dd_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2195_c3c4fc91dd_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_aae6fd58ad(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e61567be26 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e61567be26(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e61567be26"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e61567be26, unit_62b9d80a1bba, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e61567be26:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_4 as unit_62b9d80a1bba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e61567be26 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_b1061314f6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_b1061314f6, invoke, clone, state._function_code(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_b1061314f6), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:25617", "uint8ArrayToBase64", 1.0, "function uint8ArrayToBase64(bytes) {\n    let binaryString = \"\";\n    for (let i = 0; i < bytes.length; i++) {\n        binaryString += String.fromCharCode(bytes[i]);\n    }\n    return btoa(binaryString);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_db09bfdecd = False
def fn____npm_cache_packages_e149b34141797f1bdf_db09bfdecd(state, local_t2p_l2252_a76c7c5586_0, local_t2p_l2253_3096a5c0b8_1, local_t2p_l2254_daef655804_2, local_t2p_l2255_f5ea7e0899_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_db09bfdecd"
    if not _by_value:
        local_t2p_l2252_a76c7c5586_0 = local_t2p_l2252_a76c7c5586_0._value if not local_t2p_l2252_a76c7c5586_0._state else local_t2p_l2252_a76c7c5586_0.get()
        local_t2p_l2253_3096a5c0b8_1 = local_t2p_l2253_3096a5c0b8_1._value if not local_t2p_l2253_3096a5c0b8_1._state else local_t2p_l2253_3096a5c0b8_1.get()
        local_t2p_l2255_f5ea7e0899_3 = local_t2p_l2255_f5ea7e0899_3._value if not local_t2p_l2255_f5ea7e0899_3._state else local_t2p_l2255_f5ea7e0899_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_db09bfdecd, unit_51fda80c043a, unit_ad57b99a2732
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_db09bfdecd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_5 as unit_ad57b99a2732
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_db09bfdecd = True
    try:
        value_5 = local_t2p_l2253_3096a5c0b8_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2255_f5ea7e0899_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2252_a76c7c5586_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2255_f5ea7e0899_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2255_f5ea7e0899_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2255_f5ea7e0899_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l2255_f5ea7e0899_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_da3f6e1e77(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9732c7219e = False
def fn____npm_cache_packages_e149b34141797f1bdf_9732c7219e(state, local_t2p_l2256_ff1c995bc5_0, local_t2p_l2257_6d9a03741a_1, local_t2p_l2258_4d645b49bd_2, local_t2p_l2259_01420724b8_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9732c7219e"
    if not _by_value:
        local_t2p_l2256_ff1c995bc5_0 = local_t2p_l2256_ff1c995bc5_0._value if not local_t2p_l2256_ff1c995bc5_0._state else local_t2p_l2256_ff1c995bc5_0.get()
        local_t2p_l2257_6d9a03741a_1 = local_t2p_l2257_6d9a03741a_1._value if not local_t2p_l2257_6d9a03741a_1._state else local_t2p_l2257_6d9a03741a_1.get()
        local_t2p_l2259_01420724b8_3 = local_t2p_l2259_01420724b8_3._value if not local_t2p_l2259_01420724b8_3._state else local_t2p_l2259_01420724b8_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9732c7219e, unit_51fda80c043a, unit_ad57b99a2732
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9732c7219e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_5 as unit_ad57b99a2732
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9732c7219e = True
    try:
        value_5 = local_t2p_l2257_6d9a03741a_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2259_01420724b8_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2256_ff1c995bc5_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2259_01420724b8_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_dc88a08efb(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value
