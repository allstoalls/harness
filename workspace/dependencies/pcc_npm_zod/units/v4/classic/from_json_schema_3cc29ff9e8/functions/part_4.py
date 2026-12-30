# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_27aea1f8f4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_27aea1f8f4(state, local_t2p_l169_cfb1510321_0, local_t2p_l170_ee05324780_1, local_t2p_l171_a234491217_2, local_t2p_l172_329f1406cf_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_27aea1f8f4"
    if not _by_value:
        local_t2p_l172_329f1406cf_3 = local_t2p_l172_329f1406cf_3._value if not local_t2p_l172_329f1406cf_3._state else local_t2p_l172_329f1406cf_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_27aea1f8f4, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_27aea1f8f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_27aea1f8f4 = True
    try:
        value_5 = local_t2p_l172_329f1406cf_3
        value_6 = 1.0
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_6,))
        value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_5, value_7, True)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10, True)
        if value_11:
            value_13 = "element"
            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
            value_12 = value_14
        else:
            value_15 = "elements"
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
            value_12 = value_16
        return value_12
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8d95045146 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8d95045146(state, local_t2p_l1192_c7aab0fa79_0, local_t2p_l1193_dbd913d0dd_1, local_t2p_l1194_eb8a6869ea_2, local_t2p_l1195_3eea0226e0_3, local_t2p_l1196_a0afc2fcaa_4, local_t2p_l1197_7d28133d04_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8d95045146"
    if not _by_value:
        local_t2p_l1192_c7aab0fa79_0 = local_t2p_l1192_c7aab0fa79_0._value if not local_t2p_l1192_c7aab0fa79_0._state else local_t2p_l1192_c7aab0fa79_0.get()
        local_t2p_l1193_dbd913d0dd_1 = local_t2p_l1193_dbd913d0dd_1._value if not local_t2p_l1193_dbd913d0dd_1._state else local_t2p_l1193_dbd913d0dd_1.get()
        local_t2p_l1197_7d28133d04_5 = local_t2p_l1197_7d28133d04_5._value if not local_t2p_l1197_7d28133d04_5._state else local_t2p_l1197_7d28133d04_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d95045146, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d95045146:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d95045146 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "value", False, True)
        local_t2p_l1198_5d4ea10ee2_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "keys", False, True)
        local_t2p_l1199_490996e109_9 = value_9
        value_11 = local_t2p_l1198_5d4ea10ee2_7
        value_12 = local_t2p_l1197_7d28133d04_5
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "value", True)
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_13, True)
        value_15 = local_t2p_l1198_5d4ea10ee2_7
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15, True)
        value_17 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_16, True)
        value_18 = value_17
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = "object"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_19, value_21, True)
        value_23 = not (value_22)
        value_24 = value_23
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
        local_t2p_l1200_450631a926_25 = _Cell(value_25)
        while True:
            value_27 = True
            if not value_27:
                break
            try:
                value_28 = local_t2p_l1200_450631a926_25._value if not local_t2p_l1200_450631a926_25._state else local_t2p_l1200_450631a926_25.get()
                value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_28, True)
                value_30 = not (value_29)
                if value_30:
                    def value_31():
                        nonlocal local_t2p_l1192_c7aab0fa79_0, local_t2p_l1193_dbd913d0dd_1, local_t2p_l1197_7d28133d04_5
                        value_32 = local_t2p_l1198_5d4ea10ee2_7
                        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32, True)
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_33, value_34, True)
                        value_36 = value_35
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
                        local_t2p_l1200_450631a926_25._value = value_37
                        local_t2p_l1200_450631a926_25._state = 0
                    value_31()
                else:
                    def value_38():
                        nonlocal local_t2p_l1192_c7aab0fa79_0, local_t2p_l1193_dbd913d0dd_1, local_t2p_l1197_7d28133d04_5
                        raise _Break()
                    value_38()
                value_39 = local_t2p_l1200_450631a926_25._value if not local_t2p_l1200_450631a926_25._state else local_t2p_l1200_450631a926_25.get()
                value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_39, True)
                value_41 = not (value_40)
                if value_41:
                    def value_42():
                        nonlocal local_t2p_l1192_c7aab0fa79_0, local_t2p_l1193_dbd913d0dd_1, local_t2p_l1197_7d28133d04_5
                        value_43 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
                        local_t2p_l1201_bfcf2f5176_43 = value_43
                        value_45 = local_t2p_l1201_bfcf2f5176_43
                        value_46 = "isArray"
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                        value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_45, value_47, True)
                        local_t2p_l1202_1dbed34ea7_48 = value_48
                        value_50 = local_t2p_l1201_bfcf2f5176_43
                        value_51 = local_t2p_l1202_1dbed34ea7_48
                        value_52 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_50, value_51, True)
                        local_t2p_l1203_39f90e2dc3_52 = value_52
                        value_54 = local_t2p_l1203_39f90e2dc3_52
                        value_55 = local_t2p_l1201_bfcf2f5176_43
                        value_56 = local_t2p_l1202_1dbed34ea7_48
                        value_57 = local_t2p_l1198_5d4ea10ee2_7
                        value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57, True)
                        value_59 = _Cell(value_58)
                        value_60 = _Vector([value_59], 1)
                        local_t2p_l1204_5d71d4aaad_60 = _Cell(value_60)
                        value_62 = local_t2p_l1204_5d71d4aaad_60
                        value_63 = value_62
                        value_64 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_54, value_55, value_56, value_63, True)
                        value_65 = value_64
                        local_t2p_l1200_450631a926_25._value = value_65
                        local_t2p_l1200_450631a926_25._state = 0
                    value_42()
                else:
                    def value_66():
                        nonlocal local_t2p_l1192_c7aab0fa79_0, local_t2p_l1193_dbd913d0dd_1, local_t2p_l1197_7d28133d04_5
                        raise _Break()
                    value_66()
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
        value_67 = local_t2p_l1200_450631a926_25._value if not local_t2p_l1200_450631a926_25._state else local_t2p_l1200_450631a926_25.get()
        value_68 = value_67
        value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_68, True)
        if value_69:
            value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_70)
        else:
            pass
        value_71 = local_t2p_l1199_490996e109_9
        value_72 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l1205_51ff5ca962_72 = value_72
        value_74 = local_t2p_l1205_51ff5ca962_72
        value_75 = "getOwnPropertyNames"
        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
        value_77 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_74, value_76, True)
        local_t2p_l1206_497353d60a_77 = value_77
        value_79 = local_t2p_l1205_51ff5ca962_72
        value_80 = local_t2p_l1206_497353d60a_77
        value_81 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_79, value_80, True)
        local_t2p_l1207_58134b0d4f_81 = value_81
        value_83 = local_t2p_l1207_58134b0d4f_81
        value_84 = local_t2p_l1205_51ff5ca962_72
        value_85 = local_t2p_l1206_497353d60a_77
        value_86 = local_t2p_l1198_5d4ea10ee2_7
        value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86, True)
        value_88 = _Cell(value_87)
        value_89 = _Vector([value_88], 1)
        local_t2p_l1208_bb5100fe78_89 = _Cell(value_89)
        value_91 = local_t2p_l1208_bb5100fe78_89
        value_92 = value_91
        value_93 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_83, value_84, value_85, value_92, True)
        value_94 = value_93
        value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_71, value_94, True)
        value_96 = local_t2p_l1193_dbd913d0dd_1
        value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_96, "minProperties", True)
        value_98 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_99 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_97, value_98, True)
        value_100 = not (value_99)
        value_101 = value_100
        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_101,))
        local_t2p_l1209_2e2e786e38_102 = value_102
        value_104 = local_t2p_l1209_2e2e786e38_102
        value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_104, True)
        if value_105:
            value_107 = local_t2p_l1199_490996e109_9
            value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_107, True)
            value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_108, "length", True)
            value_110 = local_t2p_l1193_dbd913d0dd_1
            value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_110, "minProperties", True)
            value_112 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_109, value_111, "Lt", True)
            value_113 = value_112
            value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_113,))
            value_106 = value_114
        else:
            value_115 = local_t2p_l1209_2e2e786e38_102
            value_106 = value_115
        value_116 = value_106
        value_117 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_116, True)
        if value_117:
            value_118 = local_t2p_l1197_7d28133d04_5
            value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_118, "issues", True)
            local_t2p_l1210_f2562269ef_119 = value_119
            value_121 = local_t2p_l1210_f2562269ef_119
            value_122 = "push"
            value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_122,))
            value_124 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_121, value_123, True)
            local_t2p_l1211_2004cbb1f3_124 = value_124
            value_126 = local_t2p_l1210_f2562269ef_119
            value_127 = local_t2p_l1211_2004cbb1f3_124
            value_128 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_126, value_127, True)
            local_t2p_l1212_1a9f128058_128 = value_128
            value_130 = local_t2p_l1212_1a9f128058_128
            value_131 = local_t2p_l1210_f2562269ef_119
            value_132 = local_t2p_l1211_2004cbb1f3_124
            value_133 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l1213_2ffbcadcdd_133 = value_133
            value_135 = local_t2p_l1213_2ffbcadcdd_133
            value_136 = "object"
            value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_136,))
            value_138 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_135, "origin", value_137, True)
            value_139 = local_t2p_l1213_2ffbcadcdd_133
            value_140 = "too_small"
            value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_140,))
            value_142 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_139, "code", value_141, True)
            value_143 = local_t2p_l1213_2ffbcadcdd_133
            value_144 = local_t2p_l1193_dbd913d0dd_1
            value_145 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_144, "minProperties", True)
            value_146 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_143, "minimum", value_145, True)
            value_147 = local_t2p_l1213_2ffbcadcdd_133
            value_148 = True
            value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_148,))
            value_150 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_147, "inclusive", value_149, True)
            value_151 = local_t2p_l1213_2ffbcadcdd_133
            value_152 = "Too small: expected object to have >="
            value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_152,))
            value_154 = local_t2p_l1193_dbd913d0dd_1
            value_155 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_154, "minProperties", True)
            value_156 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_155, True)
            value_157 = " properties"
            value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_157,))
            value_159 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_156, value_158, True)
            value_160 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_153, value_159, True)
            value_161 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_151, "message", value_160, True)
            value_162 = local_t2p_l1213_2ffbcadcdd_133
            value_163 = local_t2p_l1198_5d4ea10ee2_7
            value_164 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_163, True)
            value_165 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_162, "input", value_164, True)
            value_166 = local_t2p_l1213_2ffbcadcdd_133
            value_167 = local_t2p_l1192_c7aab0fa79_0
            value_168 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_166, "inst", value_167, True)
            value_169 = local_t2p_l1213_2ffbcadcdd_133
            value_170 = True
            value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_170,))
            value_172 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_169, "continue", value_171, True)
            value_173 = local_t2p_l1213_2ffbcadcdd_133
            value_174 = value_173
            value_175 = _Cell(value_174)
            value_176 = _Vector([value_175], 1)
            local_t2p_l1214_d0c12f42cc_176 = _Cell(value_176)
            value_178 = local_t2p_l1214_d0c12f42cc_176
            value_179 = value_178
            value_180 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_130, value_131, value_132, value_179, True)
            value_181 = value_180
        else:
            pass
        value_182 = local_t2p_l1193_dbd913d0dd_1
        value_183 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_182, "maxProperties", True)
        value_184 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_185 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_183, value_184, True)
        value_186 = not (value_185)
        value_187 = value_186
        value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_187,))
        local_t2p_l1215_3a5ab4ce02_188 = value_188
        value_190 = local_t2p_l1215_3a5ab4ce02_188
        value_191 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_190, True)
        if value_191:
            value_193 = local_t2p_l1199_490996e109_9
            value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_193, True)
            value_195 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_194, "length", True)
            value_196 = local_t2p_l1193_dbd913d0dd_1
            value_197 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_196, "maxProperties", True)
            value_198 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_195, value_197, "Gt", True)
            value_199 = value_198
            value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_199,))
            value_192 = value_200
        else:
            value_201 = local_t2p_l1215_3a5ab4ce02_188
            value_192 = value_201
        value_202 = value_192
        value_203 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_202, True)
        if value_203:
            value_204 = local_t2p_l1197_7d28133d04_5
            value_205 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_204, "issues", True)
            local_t2p_l1216_857f50a0c3_205 = value_205
            value_207 = local_t2p_l1216_857f50a0c3_205
            value_208 = "push"
            value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_208,))
            value_210 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_207, value_209, True)
            local_t2p_l1217_1b81d688bf_210 = value_210
            value_212 = local_t2p_l1216_857f50a0c3_205
            value_213 = local_t2p_l1217_1b81d688bf_210
            value_214 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_212, value_213, True)
            local_t2p_l1218_4fbac1cb27_214 = value_214
            value_216 = local_t2p_l1218_4fbac1cb27_214
            value_217 = local_t2p_l1216_857f50a0c3_205
            value_218 = local_t2p_l1217_1b81d688bf_210
            value_219 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l1219_c8cb06d6da_219 = value_219
            value_221 = local_t2p_l1219_c8cb06d6da_219
            value_222 = "object"
            value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_222,))
            value_224 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_221, "origin", value_223, True)
            value_225 = local_t2p_l1219_c8cb06d6da_219
            value_226 = "too_big"
            value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_226,))
            value_228 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_225, "code", value_227, True)
            value_229 = local_t2p_l1219_c8cb06d6da_219
            value_230 = local_t2p_l1193_dbd913d0dd_1
            value_231 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_230, "maxProperties", True)
            value_232 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_229, "maximum", value_231, True)
            value_233 = local_t2p_l1219_c8cb06d6da_219
            value_234 = True
            value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_234,))
            value_236 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_233, "inclusive", value_235, True)
            value_237 = local_t2p_l1219_c8cb06d6da_219
            value_238 = "Too big: expected object to have <="
            value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_238,))
            value_240 = local_t2p_l1193_dbd913d0dd_1
            value_241 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_240, "maxProperties", True)
            value_242 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_241, True)
            value_243 = " properties"
            value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_243,))
            value_245 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_242, value_244, True)
            value_246 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_239, value_245, True)
            value_247 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_237, "message", value_246, True)
            value_248 = local_t2p_l1219_c8cb06d6da_219
            value_249 = local_t2p_l1198_5d4ea10ee2_7
            value_250 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_249, True)
            value_251 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_248, "input", value_250, True)
            value_252 = local_t2p_l1219_c8cb06d6da_219
            value_253 = local_t2p_l1192_c7aab0fa79_0
            value_254 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_252, "inst", value_253, True)
            value_255 = local_t2p_l1219_c8cb06d6da_219
            value_256 = True
            value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_256,))
            value_258 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_255, "continue", value_257, True)
            value_259 = local_t2p_l1219_c8cb06d6da_219
            value_260 = value_259
            value_261 = _Cell(value_260)
            value_262 = _Vector([value_261], 1)
            local_t2p_l1220_2a7be5cfb2_262 = _Cell(value_262)
            value_264 = local_t2p_l1220_2a7be5cfb2_262
            value_265 = value_264
            value_266 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_216, value_217, value_218, value_265, True)
            value_267 = value_266
        else:
            pass
        value_268 = local_t2p_l1193_dbd913d0dd_1
        value_269 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_268, "keySchema", True)
        value_270 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_269, True)
        if value_270:
            value_271 = local_t2p_l1199_490996e109_9
            value_272 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_271, True)
            value_273 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_272, True)
            local_t2p_l1221_e72ebc42ad_273 = value_273
            value_275 = local_t2p_l1221_e72ebc42ad_273
            value_276 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_275, 0.0, True)
            local_t2p_l1222_94c6521933_276 = value_276
            value_278 = None
            try:
                try:
                    def value_280():
                        nonlocal local_t2p_l1192_c7aab0fa79_0, local_t2p_l1193_dbd913d0dd_1, local_t2p_l1197_7d28133d04_5, local_t2p_l1222_94c6521933_276
                        while True:
                            value_281 = local_t2p_l1222_94c6521933_276
                            value_282 = value_281 >= 0.0
                            value_283 = value_282
                            if not value_283:
                                break
                            try:
                                value_284 = local_t2p_l1221_e72ebc42ad_273
                                value_285 = local_t2p_l1222_94c6521933_276
                                value_286 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_284, value_285, True)
                                value_287 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_286, True)
                                local_t2p_l1223_4ef665522d_287 = value_287
                                value_289 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
                                local_t2p_l1224_64b0c2da61_289 = value_289
                                value_291 = local_t2p_l1224_64b0c2da61_289
                                value_292 = local_t2p_l1193_dbd913d0dd_1
                                value_293 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_292, "keySchema", True)
                                local_t2p_l1225_5f46dc2204_293 = value_293
                                value_295 = local_t2p_l1225_5f46dc2204_293
                                value_296 = "safeParse"
                                value_297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_296,))
                                value_298 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_295, value_297, True)
                                local_t2p_l1226_e7e65226d2_298 = value_298
                                value_300 = local_t2p_l1225_5f46dc2204_293
                                value_301 = local_t2p_l1226_e7e65226d2_298
                                value_302 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_300, value_301, True)
                                local_t2p_l1227_ef2c531b43_302 = value_302
                                value_304 = local_t2p_l1227_ef2c531b43_302
                                value_305 = local_t2p_l1225_5f46dc2204_293
                                value_306 = local_t2p_l1226_e7e65226d2_298
                                value_307 = local_t2p_l1223_4ef665522d_287
                                value_308 = value_307
                                value_309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_308,))
                                value_310 = _Cell(value_309)
                                value_311 = _Vector([value_310], 1)
                                local_t2p_l1228_8a8582b8d4_311 = _Cell(value_311)
                                value_313 = local_t2p_l1228_8a8582b8d4_311
                                value_314 = value_313
                                value_315 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_304, value_305, value_306, value_314, True)
                                value_316 = value_315
                                value_317 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_291, value_316, True)
                                value_318 = local_t2p_l1224_64b0c2da61_289
                                value_319 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_318, True)
                                value_320 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_319, "success", True)
                                value_321 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_320, True)
                                if value_321:
                                    raise _Continue()
                                else:
                                    pass
                                value_322 = local_t2p_l1197_7d28133d04_5
                                value_323 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_322, "issues", True)
                                local_t2p_l1229_d26f282504_323 = value_323
                                value_325 = local_t2p_l1229_d26f282504_323
                                value_326 = "push"
                                value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_326,))
                                value_328 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_325, value_327, True)
                                local_t2p_l1230_61b738fa33_328 = value_328
                                value_330 = local_t2p_l1229_d26f282504_323
                                value_331 = local_t2p_l1230_61b738fa33_328
                                value_332 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_330, value_331, True)
                                local_t2p_l1231_ab187d4a51_332 = value_332
                                value_334 = local_t2p_l1231_ab187d4a51_332
                                value_335 = local_t2p_l1229_d26f282504_323
                                value_336 = local_t2p_l1230_61b738fa33_328
                                value_337 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                local_t2p_l1232_a20fc405fc_337 = value_337
                                value_339 = local_t2p_l1232_a20fc405fc_337
                                value_340 = "invalid_key"
                                value_341 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_340,))
                                value_342 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_339, "code", value_341, True)
                                value_343 = local_t2p_l1232_a20fc405fc_337
                                value_344 = "record"
                                value_345 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_344,))
                                value_346 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_343, "origin", value_345, True)
                                value_347 = local_t2p_l1232_a20fc405fc_337
                                value_348 = local_t2p_l1224_64b0c2da61_289
                                value_349 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_348, True)
                                value_350 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_349, "error", True)
                                value_351 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_350, "issues", True)
                                value_352 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_347, "issues", value_351, True)
                                value_353 = local_t2p_l1232_a20fc405fc_337
                                value_354 = local_t2p_l1223_4ef665522d_287
                                value_355 = value_354
                                value_356 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_355,))
                                value_357 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_353, "input", value_356, True)
                                value_358 = local_t2p_l1232_a20fc405fc_337
                                def value_359():
                                    nonlocal local_t2p_l1192_c7aab0fa79_0, local_t2p_l1193_dbd913d0dd_1, local_t2p_l1197_7d28133d04_5, local_t2p_l1222_94c6521933_276, local_t2p_l1223_4ef665522d_287
                                    value_360 = local_t2p_l1223_4ef665522d_287
                                    value_361 = value_360
                                    value_362 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_361,))
                                    value_363 = _Cell(value_362)
                                    value_364 = _Vector([value_363], 1)
                                    local_t2p_l1233_02930c609c_364 = _Cell(value_364)
                                    value_366 = local_t2p_l1233_02930c609c_364
                                    value_367 = value_366
                                    return value_367
                                value_368 = value_359()
                                value_369 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_368, True)
                                value_370 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_358, "path", value_369, True)
                                value_371 = local_t2p_l1232_a20fc405fc_337
                                value_372 = True
                                value_373 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_372,))
                                value_374 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_371, "continue", value_373, True)
                                value_375 = local_t2p_l1232_a20fc405fc_337
                                value_376 = value_375
                                value_377 = _Cell(value_376)
                                value_378 = _Vector([value_377], 1)
                                local_t2p_l1234_31d2410eb2_378 = _Cell(value_378)
                                value_380 = local_t2p_l1234_31d2410eb2_378
                                value_381 = value_380
                                value_382 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_334, value_335, value_336, value_381, True)
                                value_383 = value_382
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_384 = local_t2p_l1221_e72ebc42ad_273
                                value_385 = local_t2p_l1222_94c6521933_276
                                value_386 = value_385 + 1.0
                                value_387 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_384, value_386, True)
                                local_t2p_l1222_94c6521933_276 = value_387
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_280()
                except _Thrown as value_279:
                    if value_279.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l1235_32a929953e_387 = _Cell(value_279.value)
                        value_389 = None
                        try:
                            try:
                                def value_391():
                                    nonlocal local_t2p_l1192_c7aab0fa79_0, local_t2p_l1193_dbd913d0dd_1, local_t2p_l1197_7d28133d04_5, local_t2p_l1222_94c6521933_276
                                    value_392 = local_t2p_l1221_e72ebc42ad_273
                                    value_393 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_392, True)
                                value_391()
                            except _Thrown as value_390:
                                if value_390.type_key == "_exception_e18b50ad06c684":
                                    local_t2p_l1236_b2972e2f1a_393 = _Cell(value_390.value)
                                else:
                                    raise
                        except BaseException as value_390:
                            value_389 = value_390
                        if not isinstance(value_389, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_389):
                                    pass
                            except BaseException as value_390:
                                value_389 = value_390
                        if value_389 is not None:
                            raise value_389
                        value_395 = local_t2p_l1235_32a929953e_387._value if not local_t2p_l1235_32a929953e_387._state else local_t2p_l1235_32a929953e_387.get()
                        raise _Thrown("_exception_e18b50ad06c684", value_395, True)
                    else:
                        raise
            except BaseException as value_279:
                value_278 = value_279
            if not isinstance(value_278, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_278):
                        def value_396():
                            nonlocal local_t2p_l1192_c7aab0fa79_0, local_t2p_l1193_dbd913d0dd_1, local_t2p_l1197_7d28133d04_5, local_t2p_l1222_94c6521933_276
                            value_397 = local_t2p_l1221_e72ebc42ad_273
                            value_398 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_397, True)
                        value_396()
                except BaseException as value_279:
                    value_278 = value_279
            if value_278 is not None:
                raise value_278
        else:
            pass
        value_399 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_399)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2f805a52c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2f805a52c3(state, local_t2p_l1415_7f79b0c548_0, local_t2p_l1416_b1b9360b0e_1, local_t2p_l1417_99a0287a9e_2, local_t2p_l1418_902e7ed3e9_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2f805a52c3"
    if not _by_value:
        local_t2p_l1415_7f79b0c548_0 = local_t2p_l1415_7f79b0c548_0._value if not local_t2p_l1415_7f79b0c548_0._state else local_t2p_l1415_7f79b0c548_0.get()
        local_t2p_l1416_b1b9360b0e_1 = local_t2p_l1416_b1b9360b0e_1._value if not local_t2p_l1416_b1b9360b0e_1._state else local_t2p_l1416_b1b9360b0e_1.get()
        local_t2p_l1418_902e7ed3e9_3 = local_t2p_l1418_902e7ed3e9_3._value if not local_t2p_l1418_902e7ed3e9_3._state else local_t2p_l1418_902e7ed3e9_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2f805a52c3, unit_51fda80c043a, unit_84a57eab5fce
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2f805a52c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_d as unit_84a57eab5fce
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2f805a52c3 = True
    try:
        value_5 = local_t2p_l1416_b1b9360b0e_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1418_902e7ed3e9_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1415_7f79b0c548_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1418_902e7ed3e9_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1418_902e7ed3e9_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0820c124b2(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_348d55fe86 = False
def fn____npm_cache_packages_e149b34141797f1bdf_348d55fe86(state, local_t2p_l1440_c582685831_0, local_t2p_l1441_1104785d51_1, local_t2p_l1442_929abd217e_2, local_t2p_l1443_15e02f24ea_3, local_t2p_l1444_54e75e0d24_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_348d55fe86"
    if not _by_value:
        local_t2p_l1440_c582685831_0 = local_t2p_l1440_c582685831_0._value if not local_t2p_l1440_c582685831_0._state else local_t2p_l1440_c582685831_0.get()
        local_t2p_l1441_1104785d51_1 = local_t2p_l1441_1104785d51_1._value if not local_t2p_l1441_1104785d51_1._state else local_t2p_l1441_1104785d51_1.get()
        local_t2p_l1442_929abd217e_2 = local_t2p_l1442_929abd217e_2._value if not local_t2p_l1442_929abd217e_2._state else local_t2p_l1442_929abd217e_2.get()
        local_t2p_l1444_54e75e0d24_4 = local_t2p_l1444_54e75e0d24_4._value if not local_t2p_l1444_54e75e0d24_4._state else local_t2p_l1444_54e75e0d24_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_348d55fe86, unit_025fc604b542, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_348d55fe86:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_5 as unit_025fc604b542
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_348d55fe86 = True
    try:
        value_6 = local_t2p_l1440_c582685831_0
        value_7 = local_t2p_l1444_54e75e0d24_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1441_1104785d51_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1442_929abd217e_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1444_54e75e0d24_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_025fc604b542.fn____npm_cache_packages_e149b34141797f1bdf_dd5f329b48(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6aa0b6c1c8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6aa0b6c1c8(state, local_t2p_l1449_bccc8241d6_0, local_t2p_l1450_b5967a632e_1, local_t2p_l1451_1d76c18c75_2, local_t2p_l1452_e5cf3b933a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6aa0b6c1c8"
    if not _by_value:
        local_t2p_l1449_bccc8241d6_0 = local_t2p_l1449_bccc8241d6_0._value if not local_t2p_l1449_bccc8241d6_0._state else local_t2p_l1449_bccc8241d6_0.get()
        local_t2p_l1450_b5967a632e_1 = local_t2p_l1450_b5967a632e_1._value if not local_t2p_l1450_b5967a632e_1._state else local_t2p_l1450_b5967a632e_1.get()
        local_t2p_l1452_e5cf3b933a_3 = local_t2p_l1452_e5cf3b933a_3._value if not local_t2p_l1452_e5cf3b933a_3._state else local_t2p_l1452_e5cf3b933a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6aa0b6c1c8, unit_51fda80c043a, unit_84a57eab5fce
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6aa0b6c1c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_d as unit_84a57eab5fce
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6aa0b6c1c8 = True
    try:
        value_5 = local_t2p_l1450_b5967a632e_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1452_e5cf3b933a_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1449_bccc8241d6_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1452_e5cf3b933a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1452_e5cf3b933a_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_f775d1de9f(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_74add46268 = False
def fn____npm_cache_packages_e149b34141797f1bdf_74add46268(state, local_t2p_l1486_be99b795f5_0, local_t2p_l1487_b1015d86fd_1, local_t2p_l1488_22110936e9_2, local_t2p_l1489_0387b22330_3, local_t2p_l1490_39ba8a5477_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_74add46268"
    if not _by_value:
        local_t2p_l1486_be99b795f5_0 = local_t2p_l1486_be99b795f5_0._value if not local_t2p_l1486_be99b795f5_0._state else local_t2p_l1486_be99b795f5_0.get()
        local_t2p_l1487_b1015d86fd_1 = local_t2p_l1487_b1015d86fd_1._value if not local_t2p_l1487_b1015d86fd_1._state else local_t2p_l1487_b1015d86fd_1.get()
        local_t2p_l1488_22110936e9_2 = local_t2p_l1488_22110936e9_2._value if not local_t2p_l1488_22110936e9_2._state else local_t2p_l1488_22110936e9_2.get()
        local_t2p_l1490_39ba8a5477_4 = local_t2p_l1490_39ba8a5477_4._value if not local_t2p_l1490_39ba8a5477_4._state else local_t2p_l1490_39ba8a5477_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_74add46268, unit_4dccb6f79061, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_74add46268:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_8 as unit_4dccb6f79061
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_74add46268 = True
    try:
        value_6 = local_t2p_l1486_be99b795f5_0
        value_7 = local_t2p_l1490_39ba8a5477_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1487_b1015d86fd_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1488_22110936e9_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1490_39ba8a5477_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_4dccb6f79061.fn____npm_cache_packages_e149b34141797f1bdf_0cd28e596f(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e730101cb5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e730101cb5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e730101cb5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e730101cb5, unit_2b3d16df7014
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e730101cb5:
        from pcc_npm_zod.units.v4.classic import from_json_schema_3cc29ff9e8 as unit_2b3d16df7014
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e730101cb5 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9049425792
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
