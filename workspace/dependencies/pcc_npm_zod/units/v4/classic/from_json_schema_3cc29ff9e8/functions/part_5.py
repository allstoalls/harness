# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_9941937674 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9941937674(state, local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2, local_t2p_l20_414de710bd_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9941937674"
    if not _by_value:
        local_t2p_l20_414de710bd_3 = local_t2p_l20_414de710bd_3._value if not local_t2p_l20_414de710bd_3._state else local_t2p_l20_414de710bd_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9941937674, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e6652cdee45c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9941937674:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9941937674 = True
    try:
        value_5 = local_t2p_l20_414de710bd_3
        local_t2p_l21_5df930dc86_5 = value_5
        value_7 = local_t2p_l21_5df930dc86_5
        value_8 = "replace"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l22_ac72df1520_10 = value_10
        value_12 = local_t2p_l21_5df930dc86_5
        value_13 = local_t2p_l22_ac72df1520_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l23_70c7383ef8_14 = value_14
        value_16 = local_t2p_l23_70c7383ef8_14
        value_17 = local_t2p_l21_5df930dc86_5
        value_18 = local_t2p_l22_ac72df1520_10
        value_19 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/~1/g", True)
        value_20 = _Cell(value_19)
        value_21 = "/"
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_20, value_23], 2)
        local_t2p_l24_80c640f929_24 = _Cell(value_24)
        value_26 = local_t2p_l24_80c640f929_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_27, True)
        value_29 = value_28
        local_t2p_l25_e68f9c066f_29 = value_29
        value_31 = local_t2p_l25_e68f9c066f_29
        value_32 = "replace"
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
        value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_31, value_33, True)
        local_t2p_l26_3953cfda15_34 = value_34
        value_36 = local_t2p_l25_e68f9c066f_29
        value_37 = local_t2p_l26_3953cfda15_34
        value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_36, value_37, True)
        local_t2p_l27_bbe1d21ecf_38 = value_38
        value_40 = local_t2p_l27_bbe1d21ecf_38
        value_41 = local_t2p_l25_e68f9c066f_29
        value_42 = local_t2p_l26_3953cfda15_34
        value_43 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/~0/g", True)
        value_44 = _Cell(value_43)
        value_45 = "~"
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
        value_47 = _Cell(value_46)
        value_48 = _Vector([value_44, value_47], 2)
        local_t2p_l28_fa5f01525c_48 = _Cell(value_48)
        value_50 = local_t2p_l28_fa5f01525c_48
        value_51 = value_50
        value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_40, value_41, value_42, value_51, True)
        value_53 = value_52
        return value_53
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_54
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c84eec18ec = False
def fn____npm_cache_packages_e149b34141797f1bdf_c84eec18ec(state, local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2, local_t2p_l32_adacdc6612_3, local_t2p_l33_2273933e52_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c84eec18ec"
    if not _by_value:
        local_t2p_l32_adacdc6612_3 = local_t2p_l32_adacdc6612_3._value if not local_t2p_l32_adacdc6612_3._state else local_t2p_l32_adacdc6612_3.get()
        local_t2p_l33_2273933e52_4 = local_t2p_l33_2273933e52_4._value if not local_t2p_l33_2273933e52_4._state else local_t2p_l33_2273933e52_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c84eec18ec, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_a5e19b484e82, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c84eec18ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_9 as unit_a5e19b484e82
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c84eec18ec = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "path", False, True)
        local_t2p_l34_ff37ecc8ca_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "defsKey", False, True)
        local_t2p_l35_b2aa569bbd_8 = value_8
        value_10 = local_t2p_l32_adacdc6612_3
        local_t2p_l36_817f2a98e4_10 = value_10
        value_12 = local_t2p_l36_817f2a98e4_10
        value_13 = "startsWith"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l37_91a9f6584d_15 = value_15
        value_17 = local_t2p_l36_817f2a98e4_10
        value_18 = local_t2p_l37_91a9f6584d_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l38_1ba6fabe56_19 = value_19
        value_21 = local_t2p_l38_1ba6fabe56_19
        value_22 = local_t2p_l36_817f2a98e4_10
        value_23 = local_t2p_l37_91a9f6584d_15
        value_24 = "#"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_26], 1)
        local_t2p_l39_f5e4bdac94_27 = _Cell(value_27)
        value_29 = local_t2p_l39_f5e4bdac94_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_30, True)
        value_32 = value_31
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32, True)
        value_34 = not (value_33)
        value_35 = value_34
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36, True)
        if value_37:
            value_38 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_39 = "External $ref is not supported, only local refs (#/...) are allowed"
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
            value_41 = _Cell(value_40)
            value_42 = _Vector([value_41], 1)
            local_t2p_l40_8779ef86a9_42 = _Cell(value_42)
            value_44 = local_t2p_l40_8779ef86a9_42
            value_45 = value_44
            value_46 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_38, value_45, True)
            raise _Thrown("_exception_e18b50ad06c684", value_46, True)
        else:
            pass
        value_47 = local_t2p_l34_ff37ecc8ca_6
        value_48 = local_t2p_l32_adacdc6612_3
        local_t2p_l41_2e65edf862_48 = value_48
        value_50 = local_t2p_l41_2e65edf862_48
        value_51 = "slice"
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_50, value_52, True)
        local_t2p_l42_cf6373f4d7_53 = value_53
        value_55 = local_t2p_l41_2e65edf862_48
        value_56 = local_t2p_l42_cf6373f4d7_53
        value_57 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_55, value_56, True)
        local_t2p_l43_afdf41e8b9_57 = value_57
        value_59 = local_t2p_l43_afdf41e8b9_57
        value_60 = local_t2p_l41_2e65edf862_48
        value_61 = local_t2p_l42_cf6373f4d7_53
        value_62 = 1.0
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_62,))
        value_64 = _Cell(value_63)
        value_65 = _Vector([value_64], 1)
        local_t2p_l44_98e87f3811_65 = _Cell(value_65)
        value_67 = local_t2p_l44_98e87f3811_65
        value_68 = value_67
        value_69 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_59, value_60, value_61, value_68, True)
        value_70 = value_69
        local_t2p_l45_43479e4ff3_70 = value_70
        value_72 = local_t2p_l45_43479e4ff3_70
        value_73 = "split"
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
        value_75 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_72, value_74, True)
        local_t2p_l46_1d7e83e9bb_75 = value_75
        value_77 = local_t2p_l45_43479e4ff3_70
        value_78 = local_t2p_l46_1d7e83e9bb_75
        value_79 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_77, value_78, True)
        local_t2p_l47_e24738c294_79 = value_79
        value_81 = local_t2p_l47_e24738c294_79
        value_82 = local_t2p_l45_43479e4ff3_70
        value_83 = local_t2p_l46_1d7e83e9bb_75
        value_84 = "/"
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
        value_86 = _Cell(value_85)
        value_87 = _Vector([value_86], 1)
        local_t2p_l48_6e13c3f6c3_87 = _Cell(value_87)
        value_89 = local_t2p_l48_6e13c3f6c3_87
        value_90 = value_89
        value_91 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_81, value_82, value_83, value_90, True)
        value_92 = value_91
        local_t2p_l49_dfa465f779_92 = value_92
        value_94 = local_t2p_l49_dfa465f779_92
        value_95 = "filter"
        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
        value_97 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_94, value_96, True)
        local_t2p_l50_a93244f920_97 = value_97
        value_99 = local_t2p_l49_dfa465f779_92
        value_100 = local_t2p_l50_a93244f920_97
        value_101 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_99, value_100, True)
        local_t2p_l51_495981ac44_101 = value_101
        value_103 = local_t2p_l51_495981ac44_101
        value_104 = local_t2p_l49_dfa465f779_92
        value_105 = local_t2p_l50_a93244f920_97
        value_106 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Boolean", True, True)
        value_107 = _Cell(value_106)
        value_108 = _Vector([value_107], 1)
        local_t2p_l52_4223434bf1_108 = _Cell(value_108)
        value_110 = local_t2p_l52_4223434bf1_108
        value_111 = value_110
        value_112 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_103, value_104, value_105, value_111, True)
        value_113 = value_112
        value_114 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_47, value_113, True)
        value_115 = local_t2p_l34_ff37ecc8ca_6
        value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115, True)
        value_117 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_116, "length", True)
        value_118 = 0.0
        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_118,))
        value_120 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_117, value_119, True)
        value_121 = value_120
        value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_121,))
        value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_122, True)
        if value_123:
            value_124 = local_t2p_l33_2273933e52_4
            value_125 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_124, "rootSchema", True)
            raise _Return(value_125)
        else:
            pass
        value_126 = local_t2p_l35_b2aa569bbd_8
        value_127 = local_t2p_l33_2273933e52_4
        value_128 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_127, "version", True)
        value_129 = "draft-2020-12"
        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
        value_131 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_128, value_130, True)
        value_132 = value_131
        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_132,))
        value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_133, True)
        if value_134:
            value_136 = "$defs"
            value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_136,))
            value_135 = value_137
        else:
            value_138 = "definitions"
            value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
            value_135 = value_139
        value_140 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_126, value_135, True)
        value_141 = local_t2p_l34_ff37ecc8ca_6
        value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_141, True)
        value_143 = 0.0
        value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_143,))
        value_145 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_142, value_144, True)
        value_146 = local_t2p_l35_b2aa569bbd_8
        value_147 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_146, True)
        value_148 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_145, value_147, True)
        value_149 = value_148
        value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_149,))
        value_151 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_150, True)
        if value_151:
            value_152 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
            local_t2p_l53_5fc9cb59f5_152 = value_152
            value_154 = local_t2p_l53_5fc9cb59f5_152
            value_155 = local_t2p_l34_ff37ecc8ca_6
            value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155, True)
            value_157 = 1.0
            value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_157,))
            value_159 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_156, value_158, True)
            value_160 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            value_161 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_159, value_160, True)
            value_162 = value_161
            value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_162,))
            value_164 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_163, True)
            if value_164:
                value_166 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
                value_165 = value_166
            else:
                def value_167():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a5e19b484e82.fn____npm_cache_packages_e149b34141797f1bdf_2864c31520(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_167()
                    return _Function(unit_a5e19b484e82.fn____npm_cache_packages_e149b34141797f1bdf_2864c31520, invoke, clone, state._function_code(unit_a5e19b484e82.fn____npm_cache_packages_e149b34141797f1bdf_2864c31520), (state, ))
                value_168 = value_167()
                value_169 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:2593", "decodeJSONPointerSegment", 1.0, "function decodeJSONPointerSegment(segment) {\n    return segment.replace(/~1/g, \"/\").replace(/~0/g, \"~\");\n}", True, True, value_168, True)
                value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_171 = local_t2p_l34_ff37ecc8ca_6
                value_172 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_171, True)
                value_173 = 1.0
                value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_173,))
                value_175 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_172, value_174, True)
                value_176 = _Cell(value_175)
                value_177 = _Vector([value_176], 1)
                local_t2p_l54_0591951947_177 = _Cell(value_177)
                value_179 = local_t2p_l54_0591951947_177
                value_180 = value_179
                value_181 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_169, value_170, value_180, "decodeJSONPointerSegment", True, True)
                value_165 = value_181
            value_182 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_154, value_165, True)
            value_183 = local_t2p_l53_5fc9cb59f5_152
            value_184 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_183, True)
            value_185 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_184, True)
            value_186 = not (value_185)
            value_187 = value_186
            value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_187,))
            local_t2p_l55_88de113ff7_188 = value_188
            value_190 = local_t2p_l55_88de113ff7_188
            value_191 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_190, True)
            if value_191:
                value_193 = local_t2p_l55_88de113ff7_188
                value_192 = value_193
            else:
                value_194 = local_t2p_l33_2273933e52_4
                value_195 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_194, "defs", True)
                value_196 = local_t2p_l53_5fc9cb59f5_152
                value_197 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_196, True)
                value_198 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_195, value_197, True)
                value_199 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_198, True)
                value_200 = not (value_199)
                value_201 = value_200
                value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_201,))
                value_192 = value_202
            value_203 = value_192
            value_204 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_203, True)
            if value_204:
                value_205 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
                value_206 = "Reference not found: "
                value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_206,))
                value_208 = local_t2p_l32_adacdc6612_3
                value_209 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_208, True)
                value_210 = ""
                value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_210,))
                value_212 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_209, value_211, True)
                value_213 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_207, value_212, True)
                value_214 = _Cell(value_213)
                value_215 = _Vector([value_214], 1)
                local_t2p_l56_3eec12e389_215 = _Cell(value_215)
                value_217 = local_t2p_l56_3eec12e389_215
                value_218 = value_217
                value_219 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_205, value_218, True)
                raise _Thrown("_exception_e18b50ad06c684", value_219, True)
            else:
                pass
            value_220 = local_t2p_l33_2273933e52_4
            value_221 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_220, "defs", True)
            value_222 = local_t2p_l53_5fc9cb59f5_152
            value_223 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_222, True)
            value_224 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_221, value_223, True)
            raise _Return(value_224)
        else:
            pass
        value_225 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        value_226 = "Reference not found: "
        value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_226,))
        value_228 = local_t2p_l32_adacdc6612_3
        value_229 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_228, True)
        value_230 = ""
        value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_230,))
        value_232 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_229, value_231, True)
        value_233 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_227, value_232, True)
        value_234 = _Cell(value_233)
        value_235 = _Vector([value_234], 1)
        local_t2p_l57_b6d032597d_235 = _Cell(value_235)
        value_237 = local_t2p_l57_b6d032597d_235
        value_238 = value_237
        value_239 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_225, value_238, True)
        raise _Thrown("_exception_e18b50ad06c684", value_239, True)
        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_240)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5146913ddf = False
def fn____npm_cache_packages_e149b34141797f1bdf_5146913ddf(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5146913ddf"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5146913ddf, unit_3fe9f79533a7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5146913ddf:
        from pcc_npm_zod.units.v4.classic import iso_464b8f7965 as unit_3fe9f79533a7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5146913ddf = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_77a01348fb
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_31eb4811cf = False
def fn____npm_cache_packages_e149b34141797f1bdf_31eb4811cf(state, local_t2p_l1175_28e549dce9_0, local_t2p_l1176_0132ea759c_1, local_t2p_l1177_430b8f22ad_2, local_t2p_l1178_c094519707_3, local_t2p_l1179_e093c216ba_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_31eb4811cf"
    if not _by_value:
        local_t2p_l1175_28e549dce9_0 = local_t2p_l1175_28e549dce9_0._value if not local_t2p_l1175_28e549dce9_0._state else local_t2p_l1175_28e549dce9_0.get()
        local_t2p_l1176_0132ea759c_1 = local_t2p_l1176_0132ea759c_1._value if not local_t2p_l1176_0132ea759c_1._state else local_t2p_l1176_0132ea759c_1.get()
        local_t2p_l1177_430b8f22ad_2 = local_t2p_l1177_430b8f22ad_2._value if not local_t2p_l1177_430b8f22ad_2._state else local_t2p_l1177_430b8f22ad_2.get()
        local_t2p_l1179_e093c216ba_4 = local_t2p_l1179_e093c216ba_4._value if not local_t2p_l1179_e093c216ba_4._state else local_t2p_l1179_e093c216ba_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_31eb4811cf, unit_51fda80c043a, unit_a5e19b484e82
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_31eb4811cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_9 as unit_a5e19b484e82
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_31eb4811cf = True
    try:
        value_6 = local_t2p_l1175_28e549dce9_0
        value_7 = local_t2p_l1179_e093c216ba_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1176_0132ea759c_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1177_430b8f22ad_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1179_e093c216ba_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l1179_e093c216ba_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = unit_a5e19b484e82.fn____npm_cache_packages_e149b34141797f1bdf_726ca5da6a(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dd5f329b48 = False
def fn____npm_cache_packages_e149b34141797f1bdf_dd5f329b48(state, local_t2p_l1434_1598aff987_0, local_t2p_l1435_bc94475ec9_1, local_t2p_l1436_130cf73c22_2, local_t2p_l1437_9a268fad33_3, local_t2p_l1438_abc0c0ef06_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dd5f329b48"
    if not _by_value:
        local_t2p_l1434_1598aff987_0 = local_t2p_l1434_1598aff987_0._value if not local_t2p_l1434_1598aff987_0._state else local_t2p_l1434_1598aff987_0.get()
        local_t2p_l1438_abc0c0ef06_4 = local_t2p_l1438_abc0c0ef06_4._value if not local_t2p_l1438_abc0c0ef06_4._state else local_t2p_l1438_abc0c0ef06_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd5f329b48, unit_73e301235121, unit_978244ecfe9e, unit_a30dd35574e2, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd5f329b48:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_e as unit_a30dd35574e2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd5f329b48 = True
    try:
        def value_6():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_6()
            return _Function(unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee, invoke, clone, state._function_code(unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee), (state, ))
        value_7 = value_6()
        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:32198", "convertSchema", 2.0, "function convertSchema(schema, ctx) {\n    if (typeof schema === \"boolean\") {\n        return schema ? z.any() : z.never();\n    }\n    // Convert base schema first (ignoring composition keywords)\n    let baseSchema = convertBaseSchema(schema, ctx);\n    const hasExplicitType = schema.type || schema.enum !== undefined || schema.const !== undefined;\n    // Process composition keywords LAST (they can appear together)\n    // Handle anyOf - wrap base schema with union\n    if (schema.anyOf && Array.isArray(schema.anyOf)) {\n        const options = schema.anyOf.map((s) => convertSchema(s, ctx));\n        const anyOfUnion = z.union(options);\n        baseSchema = hasExplicitType ? z.intersection(baseSchema, anyOfUnion) : anyOfUnion;\n    }\n    // Handle oneOf - exclusive union (exactly one must match)\n    if (schema.oneOf && Array.isArray(schema.oneOf)) {\n        const options = schema.oneOf.map((s) => convertSchema(s, ctx));\n        const oneOfUnion = z.xor(options);\n        baseSchema = hasExplicitType ? z.intersection(baseSchema, oneOfUnion) : oneOfUnion;\n    }\n    // Handle allOf - wrap base schema with intersection\n    if (schema.allOf && Array.isArray(schema.allOf)) {\n        if (schema.allOf.length === 0) {\n            baseSchema = hasExplicitType ? baseSchema : z.any();\n        }\n        else {\n            let result = hasExplicitType ? baseSchema : convertSchema(schema.allOf[0], ctx);\n            const startIdx = hasExplicitType ? 0 : 1;\n            for (let i = startIdx; i < schema.allOf.length; i++) {\n                result = z.intersection(result, convertSchema(schema.allOf[i], ctx));\n            }\n            baseSchema = result;\n        }\n    }\n    // Handle nullable (OpenAPI 3.0)\n    if (schema.nullable === true && ctx.version === \"openapi-3.0\") {\n        baseSchema = z.nullable(baseSchema);\n    }\n    // Handle readOnly\n    if (schema.readOnly === true) {\n        baseSchema = z.readonly(baseSchema);\n    }\n    // Apply `default` so it wraps the fully-composed schema. This ensures `parse(undefined) -> default` works regardless of which branch of `convertBaseSchema` produced the inner schema (enum/const/not/typed/etc.).\n    if (schema.default !== undefined) {\n        baseSchema = baseSchema.default(schema.default);\n    }\n    // Collect non-description annotation metadata into the user-supplied registry. Description is handled separately below via `.describe()` to preserve the contract that `schema.description` reads from globalRegistry.\n    const extraMeta = {};\n    const coreMetadataKeys = [\"$id\", \"id\", \"$comment\", \"$anchor\", \"$vocabulary\", \"$dynamicRef\", \"$dynamicAnchor\"];\n    for (const key of coreMetadataKeys) {\n        if (key in schema) {\n            extraMeta[key] = schema[key];\n        }\n    }\n    const contentMetadataKeys = [\"contentEncoding\", \"contentMediaType\", \"contentSchema\"];\n    for (const key of contentMetadataKeys) {\n        if (key in schema) {\n            extraMeta[key] = schema[key];\n        }\n    }\n    // `propertyNames` and `contains` are enforced by a guard, which `toJSONSchema` cannot infer, so the original keyword is carried as metadata to keep the round-trip lossless. Only where it was actually applied: on any other type it is inert, and on a `$ref` the metadata would land on the target every reference shares. A carried subschema is copied verbatim while the root `$defs` stay behind, so one holding a `$ref` is dropped rather than emitted as a dangling reference.\n    if (schema.type === \"object\" && schema.$ref === undefined) {\n        if (schema.propertyNames !== undefined && !containsRef(schema.propertyNames)) {\n            extraMeta.propertyNames = schema.propertyNames;\n        }\n        for (const key of [\"minProperties\", \"maxProperties\"]) {\n            if (schema[key] !== undefined)\n                extraMeta[key] = schema[key];\n        }\n    }\n    if (schema.type === \"array\" && schema.$ref === undefined) {\n        if (schema.contains !== undefined && !containsRef(schema.contains)) {\n            extraMeta.contains = schema.contains;\n        }\n        for (const key of [\"uniqueItems\", \"minContains\", \"maxContains\"]) {\n            if (schema[key] !== undefined)\n                extraMeta[key] = schema[key];\n        }\n    }\n    for (const key of Object.keys(schema)) {\n        if (!RECOGNIZED_KEYS.has(key)) {\n            assignProp(extraMeta, key, schema[key]);\n        }\n    }\n    if (Object.keys(extraMeta).length > 0) {\n        ctx.registry.add(baseSchema, extraMeta);\n    }\n    // Apply description last. `.describe()` clones the schema and sets `_zod.parent` on the clone, so registry lookups on the returned reference still resolve `extraMeta` via parent inheritance.\n    if (schema.description) {\n        baseSchema = baseSchema.describe(schema.description);\n    }\n    return baseSchema;\n}", True, True, value_7, True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l1438_abc0c0ef06_4
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1434_1598aff987_0
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_11, value_13], 2)
        local_t2p_l1439_1cd52adf1f_14 = _Cell(value_14)
        value_16 = local_t2p_l1439_1cd52adf1f_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_17, "convertSchema", True, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3ca46d912a = False
def fn____npm_cache_packages_e149b34141797f1bdf_3ca46d912a(state, local_t2p_l1459_5bea5bb229_0, local_t2p_l1460_7bb92ece33_1, local_t2p_l1461_aebc4dd60f_2, local_t2p_l1462_2b7c72c32e_3, local_t2p_l1463_1d138152f1_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3ca46d912a"
    if not _by_value:
        local_t2p_l1459_5bea5bb229_0 = local_t2p_l1459_5bea5bb229_0._value if not local_t2p_l1459_5bea5bb229_0._state else local_t2p_l1459_5bea5bb229_0.get()
        local_t2p_l1460_7bb92ece33_1 = local_t2p_l1460_7bb92ece33_1._value if not local_t2p_l1460_7bb92ece33_1._state else local_t2p_l1460_7bb92ece33_1.get()
        local_t2p_l1461_aebc4dd60f_2 = local_t2p_l1461_aebc4dd60f_2._value if not local_t2p_l1461_aebc4dd60f_2._state else local_t2p_l1461_aebc4dd60f_2.get()
        local_t2p_l1463_1d138152f1_4 = local_t2p_l1463_1d138152f1_4._value if not local_t2p_l1463_1d138152f1_4._state else local_t2p_l1463_1d138152f1_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ca46d912a, unit_51fda80c043a, unit_a5e19b484e82
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ca46d912a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_9 as unit_a5e19b484e82
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ca46d912a = True
    try:
        value_6 = local_t2p_l1459_5bea5bb229_0
        value_7 = local_t2p_l1463_1d138152f1_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1460_7bb92ece33_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1461_aebc4dd60f_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1463_1d138152f1_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_a5e19b484e82.fn____npm_cache_packages_e149b34141797f1bdf_cfa6f2d640(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aded7622a1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_aded7622a1(state, local_t2p_l1560_43509ccb20_0, local_t2p_l1561_edcb7472f4_1, local_t2p_l1562_371ed14b4b_2, local_t2p_l1563_0b31a137e5_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aded7622a1"
    if not _by_value:
        local_t2p_l1560_43509ccb20_0 = local_t2p_l1560_43509ccb20_0._value if not local_t2p_l1560_43509ccb20_0._state else local_t2p_l1560_43509ccb20_0.get()
        local_t2p_l1561_edcb7472f4_1 = local_t2p_l1561_edcb7472f4_1._value if not local_t2p_l1561_edcb7472f4_1._state else local_t2p_l1561_edcb7472f4_1.get()
        local_t2p_l1563_0b31a137e5_3 = local_t2p_l1563_0b31a137e5_3._value if not local_t2p_l1563_0b31a137e5_3._state else local_t2p_l1563_0b31a137e5_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aded7622a1, unit_51fda80c043a, unit_84a57eab5fce
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aded7622a1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_d as unit_84a57eab5fce
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aded7622a1 = True
    try:
        value_5 = local_t2p_l1561_edcb7472f4_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1563_0b31a137e5_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1560_43509ccb20_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1563_0b31a137e5_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1563_0b31a137e5_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_255ce8d913(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_69eb6173d8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_69eb6173d8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_69eb6173d8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_69eb6173d8, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_69eb6173d8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_69eb6173d8 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "z", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
