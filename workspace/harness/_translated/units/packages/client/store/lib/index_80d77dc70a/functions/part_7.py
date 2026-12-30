# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_lib_index_js_shall_e635045f99 = False
def fn_packages_client_store_lib_index_js_shall_e635045f99(state, local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2, local_t2p_l22_ac72df1520_3, local_t2p_l23_70c7383ef8_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_shall_e635045f99"
    if not _by_value:
        local_t2p_l22_ac72df1520_3 = local_t2p_l22_ac72df1520_3._value if not local_t2p_l22_ac72df1520_3._state else local_t2p_l22_ac72df1520_3.get()
        local_t2p_l23_70c7383ef8_4 = local_t2p_l23_70c7383ef8_4._value if not local_t2p_l23_70c7383ef8_4._state else local_t2p_l23_70c7383ef8_4.get()
    global _linked_fn_packages_client_store_lib_index_js_shall_e635045f99, unit_0512a5b21d7f, unit_51fda80c043a, unit_59687d4ca41b, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_dd5ac2d3ca7d, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_packages_client_store_lib_index_js_shall_e635045f99:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_9 as unit_0512a5b21d7f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_0 as unit_59687d4ca41b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_3 as unit_dd5ac2d3ca7d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_store_lib_index_js_shall_e635045f99 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "tag", False, True)
        local_t2p_l24_80c640f929_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "keys", False, True)
        local_t2p_l25_e68f9c066f_8 = value_8
        value_10 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l26_3953cfda15_10 = value_10
        value_12 = local_t2p_l26_3953cfda15_10
        value_13 = "is"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l27_bbe1d21ecf_15 = value_15
        value_17 = local_t2p_l26_3953cfda15_10
        value_18 = local_t2p_l27_bbe1d21ecf_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l28_fa5f01525c_19 = value_19
        value_21 = local_t2p_l28_fa5f01525c_19
        value_22 = local_t2p_l26_3953cfda15_10
        value_23 = local_t2p_l27_bbe1d21ecf_15
        value_24 = local_t2p_l22_ac72df1520_3
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l23_70c7383ef8_4
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_25, value_27], 2)
        local_t2p_l29_4c5d1997b2_28 = _Cell(value_28)
        value_30 = local_t2p_l29_4c5d1997b2_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_31, True)
        value_33 = value_32
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_33, True)
        if value_34:
            value_35 = True
            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
            return value_36
        else:
            pass
        value_37 = local_t2p_l22_ac72df1520_3
        value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_37, True)
        value_39 = value_38
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
        value_41 = "object"
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
        value_43 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_40, value_42, True)
        value_44 = not (value_43)
        value_45 = value_44
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
        local_t2p_l30_f4b3324412_46 = _Cell(value_46)
        while True:
            value_48 = True
            if not value_48:
                break
            try:
                value_49 = local_t2p_l30_f4b3324412_46._value if not local_t2p_l30_f4b3324412_46._state else local_t2p_l30_f4b3324412_46.get()
                value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_49, True)
                value_51 = not (value_50)
                if value_51:
                    value_52 = local_t2p_l22_ac72df1520_3
                    value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_52, value_53, True)
                    value_55 = value_54
                    value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
                    local_t2p_l30_f4b3324412_46._value = value_56
                    local_t2p_l30_f4b3324412_46._state = 0
                else:
                    raise _Break()
                value_57 = local_t2p_l30_f4b3324412_46._value if not local_t2p_l30_f4b3324412_46._state else local_t2p_l30_f4b3324412_46.get()
                value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_57, True)
                value_59 = not (value_58)
                if value_59:
                    value_60 = local_t2p_l23_70c7383ef8_4
                    value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_60, True)
                    value_62 = value_61
                    value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                    value_64 = "object"
                    value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                    value_66 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_63, value_65, True)
                    value_67 = not (value_66)
                    value_68 = value_67
                    value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_68,))
                    local_t2p_l30_f4b3324412_46._value = value_69
                    local_t2p_l30_f4b3324412_46._state = 0
                else:
                    raise _Break()
                value_70 = local_t2p_l30_f4b3324412_46._value if not local_t2p_l30_f4b3324412_46._state else local_t2p_l30_f4b3324412_46.get()
                value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_70, True)
                value_72 = not (value_71)
                if value_72:
                    value_73 = local_t2p_l23_70c7383ef8_4
                    value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    value_75 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_73, value_74, True)
                    value_76 = value_75
                    value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_76,))
                    local_t2p_l30_f4b3324412_46._value = value_77
                    local_t2p_l30_f4b3324412_46._state = 0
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
        value_78 = local_t2p_l30_f4b3324412_46._value if not local_t2p_l30_f4b3324412_46._state else local_t2p_l30_f4b3324412_46.get()
        value_79 = value_78
        value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_79, True)
        if value_80:
            value_81 = False
            value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_81,))
            return value_82
        else:
            pass
        value_83 = local_t2p_l24_80c640f929_6
        value_84 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_84, "prototype", True)
        value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_85, "toString", True)
        local_t2p_l31_c45a39a612_86 = value_86
        value_88 = local_t2p_l31_c45a39a612_86
        value_89 = "call"
        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
        value_91 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_88, value_90, True)
        local_t2p_l32_adacdc6612_91 = value_91
        value_93 = local_t2p_l31_c45a39a612_86
        value_94 = local_t2p_l32_adacdc6612_91
        value_95 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_93, value_94, True)
        local_t2p_l33_2273933e52_95 = value_95
        value_97 = local_t2p_l33_2273933e52_95
        value_98 = local_t2p_l31_c45a39a612_86
        value_99 = local_t2p_l32_adacdc6612_91
        value_100 = local_t2p_l22_ac72df1520_3
        value_101 = _Cell(value_100)
        value_102 = _Vector([value_101], 1)
        local_t2p_l34_ff37ecc8ca_102 = _Cell(value_102)
        value_104 = local_t2p_l34_ff37ecc8ca_102
        value_105 = value_104
        value_106 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_97, value_98, value_99, value_105, True)
        value_107 = value_106
        value_108 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_83, value_107, True)
        value_109 = local_t2p_l24_80c640f929_6
        value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_109, True)
        value_111 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_111, "prototype", True)
        value_113 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_112, "toString", True)
        local_t2p_l35_b2aa569bbd_113 = value_113
        value_115 = local_t2p_l35_b2aa569bbd_113
        value_116 = "call"
        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_116,))
        value_118 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_115, value_117, True)
        local_t2p_l36_817f2a98e4_118 = value_118
        value_120 = local_t2p_l35_b2aa569bbd_113
        value_121 = local_t2p_l36_817f2a98e4_118
        value_122 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_120, value_121, True)
        local_t2p_l37_91a9f6584d_122 = value_122
        value_124 = local_t2p_l37_91a9f6584d_122
        value_125 = local_t2p_l35_b2aa569bbd_113
        value_126 = local_t2p_l36_817f2a98e4_118
        value_127 = local_t2p_l23_70c7383ef8_4
        value_128 = _Cell(value_127)
        value_129 = _Vector([value_128], 1)
        local_t2p_l38_1ba6fabe56_129 = _Cell(value_129)
        value_131 = local_t2p_l38_1ba6fabe56_129
        value_132 = value_131
        value_133 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_124, value_125, value_126, value_132, True)
        value_134 = value_133
        value_135 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_110, value_134, True)
        value_136 = value_135
        value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_136,))
        value_138 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_137, True)
        if value_138:
            value_139 = local_t2p_l24_80c640f929_6
            value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_139, True)
            value_141 = "[object Map]"
            value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
            value_143 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_140, value_142, True)
            value_144 = value_143
            value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_144,))
            value_146 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_145, True)
            if value_146:
                def value_147():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_59687d4ca41b.fn_packages_client_store_lib_index_js_t2p_c_01394b5731(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_147()
                    return _Function(unit_59687d4ca41b.fn_packages_client_store_lib_index_js_t2p_c_01394b5731, invoke, clone, state._function_code(unit_59687d4ca41b.fn_packages_client_store_lib_index_js_t2p_c_01394b5731), (state, ))
                value_148 = value_147()
                value_149 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_store_lib_index_js:2299", "mapsEqual", 2.0, "function mapsEqual(a, b) {\n\tif (a.size !== b.size) return false;\n\tfor (const [key, value] of a) if (!b.has(key) || !Object.is(value, b.get(key))) return false;\n\treturn true;\n}", True, True, value_148, True)
                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_151 = local_t2p_l22_ac72df1520_3
                value_152 = _Cell(value_151)
                value_153 = local_t2p_l23_70c7383ef8_4
                value_154 = _Cell(value_153)
                value_155 = _Vector([value_152, value_154], 2)
                local_t2p_l39_f5e4bdac94_155 = _Cell(value_155)
                value_157 = local_t2p_l39_f5e4bdac94_155
                value_158 = value_157
                value_159 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_149, value_150, value_158, "mapsEqual", True, True)
                return value_159
            else:
                pass
            value_160 = local_t2p_l24_80c640f929_6
            value_161 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_160, True)
            value_162 = "[object Set]"
            value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_162,))
            value_164 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_161, value_163, True)
            value_165 = value_164
            value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_165,))
            value_167 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_166, True)
            if value_167:
                def value_168():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_c_75e112c9be(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_168()
                    return _Function(unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_c_75e112c9be, invoke, clone, state._function_code(unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_c_75e112c9be), (state, ))
                value_169 = value_168()
                value_170 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_store_lib_index_js:2475", "setsEqual", 2.0, "function setsEqual(a, b) {\n\tif (a.size !== b.size) return false;\n\tfor (const value of a) if (!b.has(value)) return false;\n\treturn true;\n}", True, True, value_169, True)
                value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_172 = local_t2p_l22_ac72df1520_3
                value_173 = _Cell(value_172)
                value_174 = local_t2p_l23_70c7383ef8_4
                value_175 = _Cell(value_174)
                value_176 = _Vector([value_173, value_175], 2)
                local_t2p_l40_8779ef86a9_176 = _Cell(value_176)
                value_178 = local_t2p_l40_8779ef86a9_176
                value_179 = value_178
                value_180 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_170, value_171, value_179, "setsEqual", True, True)
                return value_180
            else:
                pass
        else:
            pass
        value_181 = local_t2p_l25_e68f9c066f_8
        value_182 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l41_2e65edf862_182 = value_182
        value_184 = local_t2p_l41_2e65edf862_182
        value_185 = "keys"
        value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_185,))
        value_187 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_184, value_186, True)
        local_t2p_l42_cf6373f4d7_187 = value_187
        value_189 = local_t2p_l41_2e65edf862_182
        value_190 = local_t2p_l42_cf6373f4d7_187
        value_191 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_189, value_190, True)
        local_t2p_l43_afdf41e8b9_191 = value_191
        value_193 = local_t2p_l43_afdf41e8b9_191
        value_194 = local_t2p_l41_2e65edf862_182
        value_195 = local_t2p_l42_cf6373f4d7_187
        value_196 = local_t2p_l22_ac72df1520_3
        value_197 = _Cell(value_196)
        value_198 = _Vector([value_197], 1)
        local_t2p_l44_98e87f3811_198 = _Cell(value_198)
        value_200 = local_t2p_l44_98e87f3811_198
        value_201 = value_200
        value_202 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_193, value_194, value_195, value_201, True)
        value_203 = value_202
        value_204 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_181, value_203, True)
        value_205 = local_t2p_l25_e68f9c066f_8
        value_206 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_205, True)
        value_207 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_206, "length", True)
        value_208 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l45_43479e4ff3_208 = value_208
        value_210 = local_t2p_l45_43479e4ff3_208
        value_211 = "keys"
        value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_211,))
        value_213 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_210, value_212, True)
        local_t2p_l46_1d7e83e9bb_213 = value_213
        value_215 = local_t2p_l45_43479e4ff3_208
        value_216 = local_t2p_l46_1d7e83e9bb_213
        value_217 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_215, value_216, True)
        local_t2p_l47_e24738c294_217 = value_217
        value_219 = local_t2p_l47_e24738c294_217
        value_220 = local_t2p_l45_43479e4ff3_208
        value_221 = local_t2p_l46_1d7e83e9bb_213
        value_222 = local_t2p_l23_70c7383ef8_4
        value_223 = _Cell(value_222)
        value_224 = _Vector([value_223], 1)
        local_t2p_l48_6e13c3f6c3_224 = _Cell(value_224)
        value_226 = local_t2p_l48_6e13c3f6c3_224
        value_227 = value_226
        value_228 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_219, value_220, value_221, value_227, True)
        value_229 = value_228
        value_230 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_229, "length", True)
        value_231 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_207, value_230, True)
        value_232 = not (value_231)
        value_233 = value_232
        value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_233,))
        value_235 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_234, True)
        if value_235:
            value_236 = False
            value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_236,))
            return value_237
        else:
            pass
        value_238 = local_t2p_l25_e68f9c066f_8
        value_239 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_238, True)
        local_t2p_l49_dfa465f779_239 = value_239
        value_241 = local_t2p_l49_dfa465f779_239
        value_242 = "every"
        value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_242,))
        value_244 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_241, value_243, True)
        local_t2p_l50_a93244f920_244 = value_244
        value_246 = local_t2p_l49_dfa465f779_239
        value_247 = local_t2p_l50_a93244f920_244
        value_248 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_246, value_247, True)
        local_t2p_l51_495981ac44_248 = value_248
        value_250 = local_t2p_l51_495981ac44_248
        value_251 = local_t2p_l49_dfa465f779_239
        value_252 = local_t2p_l50_a93244f920_244
        value_253 = local_t2p_l22_ac72df1520_3
        value_254 = _Cell(value_253)
        value_255 = local_t2p_l23_70c7383ef8_4
        value_256 = _Cell(value_255)
        def value_257(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_0512a5b21d7f.fn_packages_client_store_lib_index_js_t2p_c_f7a1d1f815(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_258 = capture0._value if not capture0._state else capture0.get()
                value_259 = _storage._copy_e18b50ad06c684(value_258, True)
                value_260 = _Cell(value_259)
                value_261 = capture1._value if not capture1._state else capture1.get()
                value_262 = _storage._copy_e18b50ad06c684(value_261, True)
                value_263 = _Cell(value_262)
                return value_257(value_260, value_263)
            return _Function(unit_0512a5b21d7f.fn_packages_client_store_lib_index_js_t2p_c_f7a1d1f815, invoke, clone, state._function_code(unit_0512a5b21d7f.fn_packages_client_store_lib_index_js_t2p_c_f7a1d1f815), (state, capture0, capture1,))
        value_264 = value_257(value_254, value_256)
        value_265 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(key) => Object.hasOwn(b, key) && Object.is(Reflect.get(a, key), Reflect.get(b, key))", False, True, value_264, True)
        value_266 = _Cell(value_265)
        value_267 = _Vector([value_266], 1)
        local_t2p_l52_4223434bf1_267 = _Cell(value_267)
        value_269 = local_t2p_l52_4223434bf1_267
        value_270 = value_269
        value_271 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_250, value_251, value_252, value_270, True)
        value_272 = value_271
        return value_272
        value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_273
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_devFr_7b3607eda7 = False
def fn_packages_client_store_lib_index_js_devFr_7b3607eda7(state, local_t2p_l158_d72a5b5a82_0, local_t2p_l159_6525af1b89_1, local_t2p_l160_dba3228c45_2, local_t2p_l161_56399994a4_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_devFr_7b3607eda7"
    if not _by_value:
        local_t2p_l161_56399994a4_3 = local_t2p_l161_56399994a4_3._value if not local_t2p_l161_56399994a4_3._state else local_t2p_l161_56399994a4_3.get()
    global _linked_fn_packages_client_store_lib_index_js_devFr_7b3607eda7, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_devFr_7b3607eda7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_devFr_7b3607eda7 = True
    try:
        value_5 = local_t2p_l161_56399994a4_3
        return value_5
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_m_d0870411f5 = False
def fn_packages_client_store_lib_index_js_t2p_m_d0870411f5(state):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_m_d0870411f5"
    global _linked_fn_packages_client_store_lib_index_js_t2p_m_d0870411f5, unit_014911dcc996, unit_42c03ace01dc, unit_cd8f1bf3f4c0
    if not _linked_fn_packages_client_store_lib_index_js_t2p_m_d0870411f5:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_npm_zustand.units.esm import vanilla_70ac10de88 as unit_42c03ace01dc
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        _linked_fn_packages_client_store_lib_index_js_t2p_m_d0870411f5 = True
    try:
        value_1 = state.global____npm_cache_packages_087394cbb9aede56c3_d6a4cfb39f
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = _Vector([value_2, value_4, value_6], 3)
        local_t2p_l168_b0cb593167_7 = _Cell(value_7)
        value_9 = local_t2p_l168_b0cb593167_7
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_m_74dee2c1ed = False
def fn_packages_client_store_lib_index_js_t2p_m_74dee2c1ed(state):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_m_74dee2c1ed"
    global _linked_fn_packages_client_store_lib_index_js_t2p_m_74dee2c1ed, unit_5f1acd6a945c, unit_870c0fcb16d1, unit_dd5ac2d3ca7d, unit_fef7d2b06412
    if not _linked_fn_packages_client_store_lib_index_js_t2p_m_74dee2c1ed:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_b as unit_870c0fcb16d1
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_3 as unit_dd5ac2d3ca7d
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_2 as unit_fef7d2b06412
        _linked_fn_packages_client_store_lib_index_js_t2p_m_74dee2c1ed = True
    try:
        def value_1():
            def invoke():
                return unit_870c0fcb16d1.fn_packages_client_store_lib_index_js_t2p_m_e5946f0377(state)
            def clone():
                return value_1()
            return _Function(unit_870c0fcb16d1.fn_packages_client_store_lib_index_js_t2p_m_e5946f0377, invoke, clone, state._function_code(unit_870c0fcb16d1.fn_packages_client_store_lib_index_js_t2p_m_e5946f0377), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "createStore", "zustand/vanilla", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return unit_fef7d2b06412.fn_packages_client_store_lib_index_js_t2p_m_6b754bb38b(state)
            def clone():
                return value_5()
            return _Function(unit_fef7d2b06412.fn_packages_client_store_lib_index_js_t2p_m_6b754bb38b, invoke, clone, state._function_code(unit_fef7d2b06412.fn_packages_client_store_lib_index_js_t2p_m_6b754bb38b), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "subscribeWithSelector", "zustand/middleware", value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_m_d0262b6ab9(state)
            def clone():
                return value_9()
            return _Function(unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_m_d0262b6ab9, invoke, clone, state._function_code(unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_m_d0262b6ab9), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "produce", "immer", value_10, True)
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_4, value_8, value_12], 3)
        local_t2p_l170_ee05324780_13 = _Cell(value_13)
        value_15 = local_t2p_l170_ee05324780_13
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_9e1a64b8cc = False
def fn_packages_client_store_lib_index_js_t2p_c_9e1a64b8cc(state, local_t2p_l213_82c75efeee_0, local_t2p_l214_0cab2ba1c0_1, local_t2p_l215_d22d0faa12_2, local_t2p_l216_8c17a7d239_3, local_t2p_l217_b4ca42f6f8_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_9e1a64b8cc"
    if not _by_value:
        local_t2p_l213_82c75efeee_0 = local_t2p_l213_82c75efeee_0._value if not local_t2p_l213_82c75efeee_0._state else local_t2p_l213_82c75efeee_0.get()
        local_t2p_l214_0cab2ba1c0_1 = local_t2p_l214_0cab2ba1c0_1._value if not local_t2p_l214_0cab2ba1c0_1._state else local_t2p_l214_0cab2ba1c0_1.get()
        local_t2p_l215_d22d0faa12_2 = local_t2p_l215_d22d0faa12_2._value if not local_t2p_l215_d22d0faa12_2._state else local_t2p_l215_d22d0faa12_2.get()
        local_t2p_l217_b4ca42f6f8_4 = local_t2p_l217_b4ca42f6f8_4._value if not local_t2p_l217_b4ca42f6f8_4._state else local_t2p_l217_b4ca42f6f8_4.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_9e1a64b8cc, unit_49228ae20139
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_9e1a64b8cc:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_d as unit_49228ae20139
        _linked_fn_packages_client_store_lib_index_js_t2p_c_9e1a64b8cc = True
    try:
        value_6 = local_t2p_l213_82c75efeee_0
        value_7 = local_t2p_l217_b4ca42f6f8_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l214_0cab2ba1c0_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l215_d22d0faa12_2
        value_12 = _Cell(value_11)
        value_13 = unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_f_821727fef6(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_6d837f9879 = False
def fn_packages_client_store_lib_index_js_t2p_c_6d837f9879(state, local_t2p_l440_8d797c0d3a_0, local_t2p_l441_8510a59661_1, local_t2p_l442_981916214f_2, local_t2p_l443_7cdff1acde_3, local_t2p_l444_0c7325cf67_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_6d837f9879"
    if not _by_value:
        local_t2p_l440_8d797c0d3a_0 = local_t2p_l440_8d797c0d3a_0._value if not local_t2p_l440_8d797c0d3a_0._state else local_t2p_l440_8d797c0d3a_0.get()
        local_t2p_l441_8510a59661_1 = local_t2p_l441_8510a59661_1._value if not local_t2p_l441_8510a59661_1._state else local_t2p_l441_8510a59661_1.get()
        local_t2p_l442_981916214f_2 = local_t2p_l442_981916214f_2._value if not local_t2p_l442_981916214f_2._state else local_t2p_l442_981916214f_2.get()
        local_t2p_l444_0c7325cf67_4 = local_t2p_l444_0c7325cf67_4._value if not local_t2p_l444_0c7325cf67_4._state else local_t2p_l444_0c7325cf67_4.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_6d837f9879, unit_51fda80c043a, unit_530bf66cb1b8
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_6d837f9879:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_c as unit_530bf66cb1b8
        _linked_fn_packages_client_store_lib_index_js_t2p_c_6d837f9879 = True
    try:
        value_6 = local_t2p_l440_8d797c0d3a_0
        value_7 = local_t2p_l444_0c7325cf67_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l441_8510a59661_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l442_981916214f_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l444_0c7325cf67_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_530bf66cb1b8.fn_packages_client_store_lib_index_js_t2p_f_c9ade17d6d(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_5679a2b8a5 = False
def fn_packages_client_store_lib_index_js_t2p_c_5679a2b8a5(state, local_t2p_l500_93817ce5d7_0, local_t2p_l501_1fb8749e80_1, local_t2p_l502_99e128b1e4_2, local_t2p_l503_ed16e6bea3_3, local_t2p_l504_6040cb87d3_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_5679a2b8a5"
    if not _by_value:
        local_t2p_l500_93817ce5d7_0 = local_t2p_l500_93817ce5d7_0._value if not local_t2p_l500_93817ce5d7_0._state else local_t2p_l500_93817ce5d7_0.get()
        local_t2p_l501_1fb8749e80_1 = local_t2p_l501_1fb8749e80_1._value if not local_t2p_l501_1fb8749e80_1._state else local_t2p_l501_1fb8749e80_1.get()
        local_t2p_l502_99e128b1e4_2 = local_t2p_l502_99e128b1e4_2._value if not local_t2p_l502_99e128b1e4_2._state else local_t2p_l502_99e128b1e4_2.get()
        local_t2p_l504_6040cb87d3_4 = local_t2p_l504_6040cb87d3_4._value if not local_t2p_l504_6040cb87d3_4._state else local_t2p_l504_6040cb87d3_4.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_5679a2b8a5, unit_51fda80c043a, unit_f6e44bf2cef1
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_5679a2b8a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_8 as unit_f6e44bf2cef1
        _linked_fn_packages_client_store_lib_index_js_t2p_c_5679a2b8a5 = True
    try:
        value_6 = local_t2p_l500_93817ce5d7_0
        value_7 = local_t2p_l504_6040cb87d3_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l501_1fb8749e80_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l502_99e128b1e4_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l504_6040cb87d3_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_f6e44bf2cef1.fn_packages_client_store_lib_index_js_t2p_f_baaa87e6d5(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_9260e7c274 = False
def fn_packages_client_store_lib_index_js_t2p_c_9260e7c274(state, local_t2p_l570_031a6232cd_0, local_t2p_l571_1d9b267f7c_1, local_t2p_l572_9c6a68fa26_2, local_t2p_l573_faea95a5e7_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_9260e7c274"
    if not _by_value:
        local_t2p_l570_031a6232cd_0 = local_t2p_l570_031a6232cd_0._value if not local_t2p_l570_031a6232cd_0._state else local_t2p_l570_031a6232cd_0.get()
        local_t2p_l571_1d9b267f7c_1 = local_t2p_l571_1d9b267f7c_1._value if not local_t2p_l571_1d9b267f7c_1._state else local_t2p_l571_1d9b267f7c_1.get()
        local_t2p_l573_faea95a5e7_3 = local_t2p_l573_faea95a5e7_3._value if not local_t2p_l573_faea95a5e7_3._state else local_t2p_l573_faea95a5e7_3.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_9260e7c274, unit_a2b21822952d
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_9260e7c274:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_4 as unit_a2b21822952d
        _linked_fn_packages_client_store_lib_index_js_t2p_c_9260e7c274 = True
    try:
        value_5 = local_t2p_l573_faea95a5e7_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l570_031a6232cd_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l571_1d9b267f7c_1
        value_10 = _Cell(value_9)
        value_11 = unit_a2b21822952d.fn_packages_client_store_lib_index_js_t2p_f_8706fbcdbe(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_b82789b4f0 = False
def fn_packages_client_store_lib_index_js_t2p_c_b82789b4f0(state, local_t2p_l581_a21ccbd132_0, local_t2p_l582_9d7e92cd4c_1, local_t2p_l583_86a49d153c_2, local_t2p_l584_57f02854f9_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_b82789b4f0"
    if not _by_value:
        local_t2p_l581_a21ccbd132_0 = local_t2p_l581_a21ccbd132_0._value if not local_t2p_l581_a21ccbd132_0._state else local_t2p_l581_a21ccbd132_0.get()
        local_t2p_l582_9d7e92cd4c_1 = local_t2p_l582_9d7e92cd4c_1._value if not local_t2p_l582_9d7e92cd4c_1._state else local_t2p_l582_9d7e92cd4c_1.get()
        local_t2p_l584_57f02854f9_3 = local_t2p_l584_57f02854f9_3._value if not local_t2p_l584_57f02854f9_3._state else local_t2p_l584_57f02854f9_3.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_b82789b4f0, unit_51fda80c043a
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_b82789b4f0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_store_lib_index_js_t2p_c_b82789b4f0 = True
    try:
        value_5 = local_t2p_l582_9d7e92cd4c_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l584_57f02854f9_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l581_a21ccbd132_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l584_57f02854f9_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l584_57f02854f9_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn_packages_client_store_lib_index_js_shall_e635045f99(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_e_233505baba = False
def fn_packages_client_store_lib_index_js_t2p_e_233505baba(state):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_e_233505baba"
    global _linked_fn_packages_client_store_lib_index_js_t2p_e_233505baba, unit_73e301235121
    if not _linked_fn_packages_client_store_lib_index_js_t2p_e_233505baba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_packages_client_store_lib_index_js_t2p_e_233505baba = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_packages_client_store_lib_index_js_t2p_c_b82789b4f0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_packages_client_store_lib_index_js_t2p_c_b82789b4f0, invoke, clone, state._function_code(fn_packages_client_store_lib_index_js_t2p_c_b82789b4f0), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_store_lib_index_js:1733", "shallowEqual", 2.0, "function shallowEqual(a, b) {\n\tif (Object.is(a, b)) return true;\n\tif (typeof a !== \"object\" || a === null || typeof b !== \"object\" || b === null) return false;\n\tconst tag = Object.prototype.toString.call(a);\n\tif (tag === Object.prototype.toString.call(b)) {\n\t\tif (tag === \"[object Map]\") return mapsEqual(a, b);\n\t\tif (tag === \"[object Set]\") return setsEqual(a, b);\n\t}\n\tconst keys = Object.keys(a);\n\tif (keys.length !== Object.keys(b).length) return false;\n\treturn keys.every((key) => Object.hasOwn(b, key) && Object.is(Reflect.get(a, key), Reflect.get(b, key)));\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js____ds_a22ebc8c73 = False
def fn_packages_client_store_lib_index_js____ds_a22ebc8c73(state):
    "Generated function: fn_packages_client_store_lib_index_js____ds_a22ebc8c73"
    global _linked_fn_packages_client_store_lib_index_js____ds_a22ebc8c73, unit_fa6768f26563
    if not _linked_fn_packages_client_store_lib_index_js____ds_a22ebc8c73:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_store_lib_index_js____ds_a22ebc8c73 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "__$dsh_client_module_manifest", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js__init_71dfac5a51 = False
def fn_packages_client_store_lib_index_js__init_71dfac5a51(state) -> None:
    "Generated function: fn_packages_client_store_lib_index_js__init_71dfac5a51"
    global _linked_fn_packages_client_store_lib_index_js__init_71dfac5a51, unit_36328be6458a
    if not _linked_fn_packages_client_store_lib_index_js__init_71dfac5a51:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_1 as unit_36328be6458a
        _linked_fn_packages_client_store_lib_index_js__init_71dfac5a51 = True
    try:
        value_1 = unit_36328be6458a.fn_packages_client_store_lib_index_js__init_e4f05cdf4a(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
