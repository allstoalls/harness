# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_9cc30317e4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9cc30317e4(state, local_t2p_l1117_af23be2dfd_0, local_t2p_l1118_aebb9bd0d5_1, local_t2p_l1119_a7f4635d43_2, local_t2p_l1120_c39107b961_3, local_t2p_l1121_bb05cbfa67_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9cc30317e4"
    if not _by_value:
        local_t2p_l1120_c39107b961_3 = local_t2p_l1120_c39107b961_3._value if not local_t2p_l1120_c39107b961_3._state else local_t2p_l1120_c39107b961_3.get()
        local_t2p_l1121_bb05cbfa67_4 = local_t2p_l1121_bb05cbfa67_4._value if not local_t2p_l1121_bb05cbfa67_4._state else local_t2p_l1121_bb05cbfa67_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9cc30317e4, unit_025fc604b542, unit_232313f05355, unit_2b3d16df7014, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_c6a971e3d376, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9cc30317e4:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_5 as unit_025fc604b542
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.classic import from_json_schema_3cc29ff9e8 as unit_2b3d16df7014
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core import registries_6ce8e88ea1 as unit_c6a971e3d376
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9cc30317e4 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "normalized", True, True)
        local_t2p_l1122_b3c1f89f72_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "version", False, True)
        local_t2p_l1123_ac5b5e871f_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "defs", False, True)
        local_t2p_l1124_23445257a5_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ctx", False, True)
        local_t2p_l1125_d5b13939e9_12 = value_12
        value_14 = local_t2p_l1120_c39107b961_3
        value_15 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_14, True)
        value_16 = value_15
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = "boolean"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_17, value_19, True)
        value_21 = value_20
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_21,))
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_22, True)
        if value_23:
            value_24 = local_t2p_l1120_c39107b961_3
            value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_24, True)
            if value_25:
                value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588
                value_27 = value_27._value if not value_27._state else value_27.get()
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_27, "z", True)
                local_t2p_l1126_0bb08889cf_28 = value_28
                value_30 = local_t2p_l1126_0bb08889cf_28
                value_31 = "any"
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_30, value_32, True)
                local_t2p_l1127_4f25995696_33 = value_33
                value_35 = local_t2p_l1126_0bb08889cf_28
                value_36 = local_t2p_l1127_4f25995696_33
                value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_35, value_36, True)
                local_t2p_l1128_a1f5f07b7e_37 = value_37
                value_39 = local_t2p_l1128_a1f5f07b7e_37
                value_40 = local_t2p_l1126_0bb08889cf_28
                value_41 = local_t2p_l1127_4f25995696_33
                value_42 = _Vector([], 0)
                local_t2p_l1129_24b8944fa4_42 = _Cell(value_42)
                value_44 = local_t2p_l1129_24b8944fa4_42
                value_45 = value_44
                value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_39, value_40, value_41, value_45, True)
                value_47 = value_46
                value_26 = value_47
            else:
                value_48 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588
                value_48 = value_48._value if not value_48._state else value_48.get()
                value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_48, "z", True)
                local_t2p_l1130_1245eab668_49 = value_49
                value_51 = local_t2p_l1130_1245eab668_49
                value_52 = "never"
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_51, value_53, True)
                local_t2p_l1131_ecf8788dfa_54 = value_54
                value_56 = local_t2p_l1130_1245eab668_49
                value_57 = local_t2p_l1131_ecf8788dfa_54
                value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_56, value_57, True)
                local_t2p_l1132_4570ac54ee_58 = value_58
                value_60 = local_t2p_l1132_4570ac54ee_58
                value_61 = local_t2p_l1130_1245eab668_49
                value_62 = local_t2p_l1131_ecf8788dfa_54
                value_63 = _Vector([], 0)
                local_t2p_l1133_0ef4a9882e_63 = _Cell(value_63)
                value_65 = local_t2p_l1133_0ef4a9882e_63
                value_66 = value_65
                value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_60, value_61, value_62, value_66, True)
                value_68 = value_67
                value_26 = value_68
            raise _Return(value_26)
        else:
            pass
        value_69 = local_t2p_l1122_b3c1f89f72_6
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_71 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_69, value_70, True)
        value_72 = None
        try:
            try:
                def value_74():
                    nonlocal local_t2p_l1120_c39107b961_3, local_t2p_l1121_bb05cbfa67_4
                    value_75 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
                    local_t2p_l1134_0760a10d62_75 = value_75
                    value_77 = local_t2p_l1134_0760a10d62_75
                    value_78 = "parse"
                    value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
                    value_80 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_77, value_79, True)
                    local_t2p_l1135_2adecf0759_80 = value_80
                    value_82 = local_t2p_l1134_0760a10d62_75
                    value_83 = local_t2p_l1135_2adecf0759_80
                    value_84 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_82, value_83, True)
                    local_t2p_l1136_47c7ec5d96_84 = value_84
                    value_86 = local_t2p_l1136_47c7ec5d96_84
                    value_87 = local_t2p_l1134_0760a10d62_75
                    value_88 = local_t2p_l1135_2adecf0759_80
                    value_89 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
                    local_t2p_l1137_12b0df9f81_89 = value_89
                    value_91 = local_t2p_l1137_12b0df9f81_89
                    value_92 = "stringify"
                    value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
                    value_94 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_91, value_93, True)
                    local_t2p_l1138_803c20f5a9_94 = value_94
                    value_96 = local_t2p_l1137_12b0df9f81_89
                    value_97 = local_t2p_l1138_803c20f5a9_94
                    value_98 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_96, value_97, True)
                    local_t2p_l1139_adc0719576_98 = value_98
                    value_100 = local_t2p_l1139_adc0719576_98
                    value_101 = local_t2p_l1137_12b0df9f81_89
                    value_102 = local_t2p_l1138_803c20f5a9_94
                    value_103 = local_t2p_l1120_c39107b961_3
                    value_104 = _Cell(value_103)
                    value_105 = _Vector([value_104], 1)
                    local_t2p_l1140_d1dba124eb_105 = _Cell(value_105)
                    value_107 = local_t2p_l1140_d1dba124eb_105
                    value_108 = value_107
                    value_109 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_100, value_101, value_102, value_108, True)
                    value_110 = value_109
                    value_111 = _Cell(value_110)
                    value_112 = _Vector([value_111], 1)
                    local_t2p_l1141_7fa8b14fcb_112 = _Cell(value_112)
                    value_114 = local_t2p_l1141_7fa8b14fcb_112
                    value_115 = value_114
                    value_116 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_86, value_87, value_88, value_115, True)
                    value_117 = value_116
                    return value_117
                value_118 = value_74()
                local_t2p_l1142_1894439895_118 = value_118
                value_120 = local_t2p_l1122_b3c1f89f72_6
                value_121 = local_t2p_l1142_1894439895_118
                value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_120, value_121, True)
                value_123 = local_t2p_l1142_1894439895_118
                value_124 = value_123
                value_125 = value_124
            except _Thrown as value_73:
                if value_73.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1143_8eebfb4069_125 = _Cell(value_73.value)
                    value_127 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
                    value_128 = "fromJSONSchema input is not valid JSON (possibly cyclic); use $defs/$ref for recursive schemas"
                    value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_128,))
                    value_130 = _Cell(value_129)
                    value_131 = _Vector([value_130], 1)
                    local_t2p_l1144_c87b11c899_131 = _Cell(value_131)
                    value_133 = local_t2p_l1144_c87b11c899_131
                    value_134 = value_133
                    value_135 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_127, value_134, True)
                    raise _Thrown("_exception_e18b50ad06c684", value_135, True)
                else:
                    raise
        except BaseException as value_73:
            value_72 = value_73
        if not isinstance(value_72, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_72):
                    pass
            except BaseException as value_73:
                value_72 = value_73
        if value_72 is not None:
            raise value_72
        value_136 = local_t2p_l1123_ac5b5e871f_8
        def value_137():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_025fc604b542.fn____npm_cache_packages_e149b34141797f1bdf_aded7622a1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_137()
            return _Function(unit_025fc604b542.fn____npm_cache_packages_e149b34141797f1bdf_aded7622a1, invoke, clone, state._function_code(unit_025fc604b542.fn____npm_cache_packages_e149b34141797f1bdf_aded7622a1), (state, ))
        value_138 = value_137()
        value_139 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:1723", "detectVersion", 2.0, "function detectVersion(schema, defaultTarget) {\n    const $schema = schema.$schema;\n    if ($schema === \"https://json-schema.org/draft/2020-12/schema\") {\n        return \"draft-2020-12\";\n    }\n    if ($schema === \"http://json-schema.org/draft-07/schema#\") {\n        return \"draft-7\";\n    }\n    if ($schema === \"http://json-schema.org/draft-04/schema#\") {\n        return \"draft-4\";\n    }\n    // Use defaultTarget if provided, otherwise default to draft-2020-12\n    return defaultTarget ?? \"draft-2020-12\";\n}", True, True, value_138, True)
        value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_141 = local_t2p_l1122_b3c1f89f72_6
        value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_141, True)
        value_143 = _Cell(value_142)
        value_144 = local_t2p_l1121_bb05cbfa67_4
        local_t2p_l1145_410750a4d8_144 = value_144
        value_146 = local_t2p_l1145_410750a4d8_144
        value_147 = value_146.tag
        value_148 = value_147 == 0
        value_149 = value_148
        if not value_148:
            value_150 = local_t2p_l1145_410750a4d8_144
            value_151 = value_150.tag
            value_152 = value_151 == 1
            value_149 = value_152
        if value_149:
            value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_153 = value_154
        else:
            value_155 = local_t2p_l1145_410750a4d8_144
            value_156 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_155, "defaultTarget", True)
            value_153 = value_156
        value_157 = value_153
        value_158 = _Cell(value_157)
        value_159 = _Vector([value_143, value_158], 2)
        local_t2p_l1146_cfff42b6f7_159 = _Cell(value_159)
        value_161 = local_t2p_l1146_cfff42b6f7_159
        value_162 = value_161
        value_163 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_139, value_140, value_162, "detectVersion", True, True)
        value_164 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_136, value_163, True)
        value_165 = local_t2p_l1124_23445257a5_10
        value_166 = local_t2p_l1122_b3c1f89f72_6
        value_167 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_166, True)
        value_168 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_167, "$defs", True)
        local_t2p_l1147_0f0441cc3f_168 = _Cell(value_168)
        while True:
            value_170 = True
            if not value_170:
                break
            try:
                value_171 = local_t2p_l1147_0f0441cc3f_168._value if not local_t2p_l1147_0f0441cc3f_168._state else local_t2p_l1147_0f0441cc3f_168.get()
                value_172 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_171, True)
                value_173 = not (value_172)
                if value_173:
                    def value_174():
                        nonlocal local_t2p_l1120_c39107b961_3, local_t2p_l1121_bb05cbfa67_4
                        value_175 = local_t2p_l1122_b3c1f89f72_6
                        value_176 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_175, True)
                        value_177 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_176, "definitions", True)
                        local_t2p_l1147_0f0441cc3f_168._value = value_177
                        local_t2p_l1147_0f0441cc3f_168._state = 0
                    value_174()
                else:
                    def value_178():
                        nonlocal local_t2p_l1120_c39107b961_3, local_t2p_l1121_bb05cbfa67_4
                        raise _Break()
                    value_178()
                value_179 = local_t2p_l1147_0f0441cc3f_168._value if not local_t2p_l1147_0f0441cc3f_168._state else local_t2p_l1147_0f0441cc3f_168.get()
                value_180 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_179, True)
                value_181 = not (value_180)
                if value_181:
                    def value_182():
                        nonlocal local_t2p_l1120_c39107b961_3, local_t2p_l1121_bb05cbfa67_4
                        value_183 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        local_t2p_l1148_47a2de92d5_183 = value_183
                        value_185 = local_t2p_l1148_47a2de92d5_183
                        value_186 = value_185
                        local_t2p_l1147_0f0441cc3f_168._value = value_186
                        local_t2p_l1147_0f0441cc3f_168._state = 0
                    value_182()
                else:
                    def value_187():
                        nonlocal local_t2p_l1120_c39107b961_3, local_t2p_l1121_bb05cbfa67_4
                        raise _Break()
                    value_187()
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
        value_188 = local_t2p_l1147_0f0441cc3f_168._value if not local_t2p_l1147_0f0441cc3f_168._state else local_t2p_l1147_0f0441cc3f_168.get()
        value_189 = value_188
        value_190 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_165, value_189, True)
        value_191 = local_t2p_l1125_d5b13939e9_12
        value_192 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1149_9821e3a5c3_192 = value_192
        value_194 = local_t2p_l1149_9821e3a5c3_192
        value_195 = local_t2p_l1123_ac5b5e871f_8
        value_196 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_195, True)
        value_197 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_194, "version", value_196, True)
        value_198 = local_t2p_l1149_9821e3a5c3_192
        value_199 = local_t2p_l1124_23445257a5_10
        value_200 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_199, True)
        value_201 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_198, "defs", value_200, True)
        value_202 = local_t2p_l1149_9821e3a5c3_192
        value_203 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Map", True, True)
        value_204 = _Vector([], 0)
        local_t2p_l1150_5c304d2740_204 = _Cell(value_204)
        value_206 = local_t2p_l1150_5c304d2740_204
        value_207 = value_206
        value_208 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_203, value_207, True)
        value_209 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_202, "refs", value_208, True)
        value_210 = local_t2p_l1149_9821e3a5c3_192
        value_211 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
        value_212 = _Vector([], 0)
        local_t2p_l1151_df4acaaa09_212 = _Cell(value_212)
        value_214 = local_t2p_l1151_df4acaaa09_212
        value_215 = value_214
        value_216 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_211, value_215, True)
        value_217 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_210, "processing", value_216, True)
        value_218 = local_t2p_l1149_9821e3a5c3_192
        value_219 = local_t2p_l1122_b3c1f89f72_6
        value_220 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_219, True)
        value_221 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_218, "rootSchema", value_220, True)
        value_222 = local_t2p_l1149_9821e3a5c3_192
        value_223 = local_t2p_l1121_bb05cbfa67_4
        local_t2p_l1152_98e9b8f484_223 = value_223
        value_225 = local_t2p_l1152_98e9b8f484_223
        value_226 = value_225.tag
        value_227 = value_226 == 0
        value_228 = value_227
        if not value_227:
            value_229 = local_t2p_l1152_98e9b8f484_223
            value_230 = value_229.tag
            value_231 = value_230 == 1
            value_228 = value_231
        if value_228:
            value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_232 = value_233
        else:
            value_234 = local_t2p_l1152_98e9b8f484_223
            value_235 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_234, "registry", True)
            value_232 = value_235
        value_236 = value_232
        local_t2p_l1153_6cd3bb7472_236 = value_236
        value_238 = local_t2p_l1153_6cd3bb7472_236
        value_239 = value_238.tag
        value_240 = value_239 == 0
        value_241 = value_240
        if not value_240:
            value_242 = local_t2p_l1153_6cd3bb7472_236
            value_243 = value_242.tag
            value_244 = value_243 == 1
            value_241 = value_244
        if value_241:
            value_246 = state.global____npm_cache_packages_e149b34141797f1bdf_43669fa668
            value_246 = value_246._value if not value_246._state else value_246.get()
            value_247 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_246, "globalRegistry", "globalRegistry", True)
            value_245 = value_247
        else:
            value_248 = local_t2p_l1153_6cd3bb7472_236
            value_245 = value_248
        value_249 = value_245
        value_250 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_222, "registry", value_249, True)
        value_251 = local_t2p_l1149_9821e3a5c3_192
        value_252 = value_251
        value_253 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_191, value_252, True)
        def value_254():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_254()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee), (state, ))
        value_255 = value_254()
        value_256 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:32198", "convertSchema", 2.0, "function convertSchema(schema, ctx) {\n    if (typeof schema === \"boolean\") {\n        return schema ? z.any() : z.never();\n    }\n    // Convert base schema first (ignoring composition keywords)\n    let baseSchema = convertBaseSchema(schema, ctx);\n    const hasExplicitType = schema.type || schema.enum !== undefined || schema.const !== undefined;\n    // Process composition keywords LAST (they can appear together)\n    // Handle anyOf - wrap base schema with union\n    if (schema.anyOf && Array.isArray(schema.anyOf)) {\n        const options = schema.anyOf.map((s) => convertSchema(s, ctx));\n        const anyOfUnion = z.union(options);\n        baseSchema = hasExplicitType ? z.intersection(baseSchema, anyOfUnion) : anyOfUnion;\n    }\n    // Handle oneOf - exclusive union (exactly one must match)\n    if (schema.oneOf && Array.isArray(schema.oneOf)) {\n        const options = schema.oneOf.map((s) => convertSchema(s, ctx));\n        const oneOfUnion = z.xor(options);\n        baseSchema = hasExplicitType ? z.intersection(baseSchema, oneOfUnion) : oneOfUnion;\n    }\n    // Handle allOf - wrap base schema with intersection\n    if (schema.allOf && Array.isArray(schema.allOf)) {\n        if (schema.allOf.length === 0) {\n            baseSchema = hasExplicitType ? baseSchema : z.any();\n        }\n        else {\n            let result = hasExplicitType ? baseSchema : convertSchema(schema.allOf[0], ctx);\n            const startIdx = hasExplicitType ? 0 : 1;\n            for (let i = startIdx; i < schema.allOf.length; i++) {\n                result = z.intersection(result, convertSchema(schema.allOf[i], ctx));\n            }\n            baseSchema = result;\n        }\n    }\n    // Handle nullable (OpenAPI 3.0)\n    if (schema.nullable === true && ctx.version === \"openapi-3.0\") {\n        baseSchema = z.nullable(baseSchema);\n    }\n    // Handle readOnly\n    if (schema.readOnly === true) {\n        baseSchema = z.readonly(baseSchema);\n    }\n    // Apply `default` so it wraps the fully-composed schema. This ensures `parse(undefined) -> default` works regardless of which branch of `convertBaseSchema` produced the inner schema (enum/const/not/typed/etc.).\n    if (schema.default !== undefined) {\n        baseSchema = baseSchema.default(schema.default);\n    }\n    // Collect non-description annotation metadata into the user-supplied registry. Description is handled separately below via `.describe()` to preserve the contract that `schema.description` reads from globalRegistry.\n    const extraMeta = {};\n    const coreMetadataKeys = [\"$id\", \"id\", \"$comment\", \"$anchor\", \"$vocabulary\", \"$dynamicRef\", \"$dynamicAnchor\"];\n    for (const key of coreMetadataKeys) {\n        if (key in schema) {\n            extraMeta[key] = schema[key];\n        }\n    }\n    const contentMetadataKeys = [\"contentEncoding\", \"contentMediaType\", \"contentSchema\"];\n    for (const key of contentMetadataKeys) {\n        if (key in schema) {\n            extraMeta[key] = schema[key];\n        }\n    }\n    // `propertyNames` and `contains` are enforced by a guard, which `toJSONSchema` cannot infer, so the original keyword is carried as metadata to keep the round-trip lossless. Only where it was actually applied: on any other type it is inert, and on a `$ref` the metadata would land on the target every reference shares. A carried subschema is copied verbatim while the root `$defs` stay behind, so one holding a `$ref` is dropped rather than emitted as a dangling reference.\n    if (schema.type === \"object\" && schema.$ref === undefined) {\n        if (schema.propertyNames !== undefined && !containsRef(schema.propertyNames)) {\n            extraMeta.propertyNames = schema.propertyNames;\n        }\n        for (const key of [\"minProperties\", \"maxProperties\"]) {\n            if (schema[key] !== undefined)\n                extraMeta[key] = schema[key];\n        }\n    }\n    if (schema.type === \"array\" && schema.$ref === undefined) {\n        if (schema.contains !== undefined && !containsRef(schema.contains)) {\n            extraMeta.contains = schema.contains;\n        }\n        for (const key of [\"uniqueItems\", \"minContains\", \"maxContains\"]) {\n            if (schema[key] !== undefined)\n                extraMeta[key] = schema[key];\n        }\n    }\n    for (const key of Object.keys(schema)) {\n        if (!RECOGNIZED_KEYS.has(key)) {\n            assignProp(extraMeta, key, schema[key]);\n        }\n    }\n    if (Object.keys(extraMeta).length > 0) {\n        ctx.registry.add(baseSchema, extraMeta);\n    }\n    // Apply description last. `.describe()` clones the schema and sets `_zod.parent` on the clone, so registry lookups on the returned reference still resolve `extraMeta` via parent inheritance.\n    if (schema.description) {\n        baseSchema = baseSchema.describe(schema.description);\n    }\n    return baseSchema;\n}", True, True, value_255, True)
        value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_258 = local_t2p_l1122_b3c1f89f72_6
        value_259 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_258, True)
        value_260 = _Cell(value_259)
        value_261 = local_t2p_l1125_d5b13939e9_12
        value_262 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_261, True)
        value_263 = _Cell(value_262)
        value_264 = _Vector([value_260, value_263], 2)
        local_t2p_l1154_e0e91b4285_264 = _Cell(value_264)
        value_266 = local_t2p_l1154_e0e91b4285_264
        value_267 = value_266
        value_268 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_256, value_257, value_267, "convertSchema", True, True)
        raise _Return(value_268)
        value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_269)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c935f68bd4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c935f68bd4(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c935f68bd4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c935f68bd4, unit_2b3d16df7014, unit_5f1acd6a945c, unit_a0145784101d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c935f68bd4:
        from pcc_npm_zod.units.v4.classic import from_json_schema_3cc29ff9e8 as unit_2b3d16df7014
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_3 as unit_a0145784101d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c935f68bd4 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9049425792
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_a0145784101d.fn____npm_cache_packages_e149b34141797f1bdf_9e96293b46(state)
            def clone():
                return value_2()
            return _Function(unit_a0145784101d.fn____npm_cache_packages_e149b34141797f1bdf_9e96293b46, invoke, clone, state._function_code(unit_a0145784101d.fn____npm_cache_packages_e149b34141797f1bdf_9e96293b46), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "fromJSONSchema", value_1, "fromJSONSchema_37139", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_5], 1)
        local_t2p_l1163_0385e4fdb4_6 = _Cell(value_6)
        value_8 = local_t2p_l1163_0385e4fdb4_6
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0a4f920dba = False
def fn____npm_cache_packages_e149b34141797f1bdf_0a4f920dba(state, local_t2p_l1300_e1827f414e_0, local_t2p_l1301_92099740ff_1, local_t2p_l1302_fa0bc6be84_2, local_t2p_l1303_885e366366_3, local_t2p_l1304_72c49bd72d_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0a4f920dba"
    if not _by_value:
        local_t2p_l1300_e1827f414e_0 = local_t2p_l1300_e1827f414e_0._value if not local_t2p_l1300_e1827f414e_0._state else local_t2p_l1300_e1827f414e_0.get()
        local_t2p_l1304_72c49bd72d_4 = local_t2p_l1304_72c49bd72d_4._value if not local_t2p_l1304_72c49bd72d_4._state else local_t2p_l1304_72c49bd72d_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a4f920dba, unit_1bf7917af486, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e027055a89dc, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a4f920dba:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_a as unit_1bf7917af486
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_1 as unit_e027055a89dc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a4f920dba = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "items", False, True)
        local_t2p_l1305_e2e8581b30_6 = value_6
        value_8 = local_t2p_l1305_e2e8581b30_6
        value_9 = local_t2p_l1304_72c49bd72d_4
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "value", True)
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_10, True)
        value_12 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
        local_t2p_l1306_3a991e7162_12 = value_12
        value_14 = local_t2p_l1306_3a991e7162_12
        value_15 = "isArray"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_14, value_16, True)
        local_t2p_l1307_19d812566a_17 = value_17
        value_19 = local_t2p_l1306_3a991e7162_12
        value_20 = local_t2p_l1307_19d812566a_17
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_20, True)
        local_t2p_l1308_189a6aafe6_21 = value_21
        value_23 = local_t2p_l1308_189a6aafe6_21
        value_24 = local_t2p_l1306_3a991e7162_12
        value_25 = local_t2p_l1307_19d812566a_17
        value_26 = local_t2p_l1305_e2e8581b30_6
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26, True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_28], 1)
        local_t2p_l1309_270e541cf8_29 = _Cell(value_29)
        value_31 = local_t2p_l1309_270e541cf8_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_23, value_24, value_25, value_32, True)
        value_34 = value_33
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_34, True)
        value_36 = not (value_35)
        value_37 = value_36
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_38, True)
        if value_39:
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_40)
        else:
            pass
        value_41 = local_t2p_l1300_e1827f414e_0
        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_41, "uniqueItems", True)
        value_43 = True
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
        value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_42, value_44, True)
        value_46 = value_45
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_46,))
        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
        if value_48:
            value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "firstSeen", False, True)
            local_t2p_l1310_3613d8cd44_49 = value_49
            value_51 = local_t2p_l1310_3613d8cd44_49
            value_52 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Map", True, True)
            value_53 = _Vector([], 0)
            local_t2p_l1311_97e8d11cca_53 = _Cell(value_53)
            value_55 = local_t2p_l1311_97e8d11cca_53
            value_56 = value_55
            value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_52, value_56, True)
            value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_51, value_57, True)
            value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
            local_t2p_l1312_27ee713011_59 = _Cell(value_59)
            value_61 = local_t2p_l1312_27ee713011_59._value if not local_t2p_l1312_27ee713011_59._state else local_t2p_l1312_27ee713011_59.get()
            value_62 = 0.0
            value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_62,))
            value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_61, value_63, True)
            value_65 = local_t2p_l1312_27ee713011_59._value if not local_t2p_l1312_27ee713011_59._state else local_t2p_l1312_27ee713011_59.get()
            value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_65, True)
            local_t2p_l1312_27ee713011_59._value = value_66
            local_t2p_l1312_27ee713011_59._state = 0
            while True:
                value_67 = local_t2p_l1312_27ee713011_59._value if not local_t2p_l1312_27ee713011_59._state else local_t2p_l1312_27ee713011_59.get()
                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67, True)
                value_69 = local_t2p_l1305_e2e8581b30_6
                value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69, True)
                value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_70, "length", True)
                value_72 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_68, value_71, "Lt", True)
                value_73 = value_72
                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_73,))
                value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_74, True)
                value_76 = value_75
                if not value_76:
                    break
                try:
                    def value_77():
                        nonlocal local_t2p_l1300_e1827f414e_0, local_t2p_l1304_72c49bd72d_4
                        value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
                        local_t2p_l1313_2e9ecc8816_78 = value_78
                        value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "first", False, True)
                        local_t2p_l1314_037bf3f312_80 = value_80
                        value_82 = local_t2p_l1313_2e9ecc8816_78
                        def value_83():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_a35a2c82f8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_83()
                            return _Function(unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_a35a2c82f8, invoke, clone, state._function_code(unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_a35a2c82f8), (state, ))
                        value_84 = value_83()
                        value_85 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:6138", "canonicalKey", 2.0, "function canonicalKey(value, seen) {\n    if (value === null)\n        return \"z\";\n    const type = typeof value;\n    if (type !== \"object\") {\n        if (type === \"number\" && Number.isNaN(value))\n            return null;\n        const raw = String(value);\n        return `${type[0]}${raw.length}:${raw}`;\n    }\n    if (seen.has(value))\n        return null;\n    seen.add(value);\n    try {\n        if (Array.isArray(value)) {\n            const parts = [];\n            for (const item of value) {\n                const key = canonicalKey(item, seen);\n                if (key === null)\n                    return null;\n                parts.push(key);\n            }\n            return `a${parts.length}:[${parts.join(\",\")}]`;\n        }\n        const keys = Object.keys(value).sort();\n        const parts = [];\n        for (const k of keys) {\n            const key = canonicalKey(value[k], seen);\n            if (key === null)\n                return null;\n            parts.push(`${k.length}:${k}=${key}`);\n        }\n        return `o${parts.length}:{${parts.join(\",\")}}`;\n    }\n    finally {\n        seen.delete(value);\n    }\n}", True, True, value_84, True)
                        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_87 = local_t2p_l1305_e2e8581b30_6
                        value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_87, True)
                        value_89 = local_t2p_l1312_27ee713011_59._value if not local_t2p_l1312_27ee713011_59._state else local_t2p_l1312_27ee713011_59.get()
                        value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89, True)
                        value_91 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_88, value_90, True)
                        value_92 = _Cell(value_91)
                        value_93 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Set", True, True)
                        value_94 = _Vector([], 0)
                        local_t2p_l1315_6d85839cc5_94 = _Cell(value_94)
                        value_96 = local_t2p_l1315_6d85839cc5_94
                        value_97 = value_96
                        value_98 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_93, value_97, True)
                        value_99 = _Cell(value_98)
                        value_100 = _Vector([value_92, value_99], 2)
                        local_t2p_l1316_94b83c0777_100 = _Cell(value_100)
                        value_102 = local_t2p_l1316_94b83c0777_100
                        value_103 = value_102
                        value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_85, value_86, value_103, "canonicalKey", True, True)
                        value_105 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_82, value_104, True)
                        value_106 = local_t2p_l1313_2e9ecc8816_78
                        value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106, True)
                        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        value_109 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_107, value_108, True)
                        value_110 = value_109
                        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_110,))
                        value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_111, True)
                        if value_112:
                            raise _Continue()
                        else:
                            pass
                        value_113 = local_t2p_l1314_037bf3f312_80
                        value_114 = local_t2p_l1310_3613d8cd44_49
                        value_115 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_114, True)
                        local_t2p_l1317_65ba9e4b78_115 = value_115
                        value_117 = local_t2p_l1317_65ba9e4b78_115
                        value_118 = "get"
                        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
                        value_120 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_117, value_119, True)
                        local_t2p_l1318_7602cd944c_120 = value_120
                        value_122 = local_t2p_l1317_65ba9e4b78_115
                        value_123 = local_t2p_l1318_7602cd944c_120
                        value_124 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_122, value_123, True)
                        local_t2p_l1319_8e6c12d567_124 = value_124
                        value_126 = local_t2p_l1319_8e6c12d567_124
                        value_127 = local_t2p_l1317_65ba9e4b78_115
                        value_128 = local_t2p_l1318_7602cd944c_120
                        value_129 = local_t2p_l1313_2e9ecc8816_78
                        value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_129, True)
                        value_131 = _Cell(value_130)
                        value_132 = _Vector([value_131], 1)
                        local_t2p_l1320_0e63055124_132 = _Cell(value_132)
                        value_134 = local_t2p_l1320_0e63055124_132
                        value_135 = value_134
                        value_136 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_126, value_127, value_128, value_135, True)
                        value_137 = value_136
                        value_138 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_113, value_137, True)
                        value_139 = local_t2p_l1314_037bf3f312_80
                        value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_139, True)
                        value_141 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
                        value_142 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_140, value_141, True)
                        value_143 = value_142
                        value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_143,))
                        value_145 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_144, True)
                        if value_145:
                            value_146 = local_t2p_l1310_3613d8cd44_49
                            value_147 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_146, True)
                            local_t2p_l1321_25514f801d_147 = value_147
                            value_149 = local_t2p_l1321_25514f801d_147
                            value_150 = "set"
                            value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_150,))
                            value_152 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_149, value_151, True)
                            local_t2p_l1322_756a391089_152 = value_152
                            value_154 = local_t2p_l1321_25514f801d_147
                            value_155 = local_t2p_l1322_756a391089_152
                            value_156 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_154, value_155, True)
                            local_t2p_l1323_d093f98300_156 = value_156
                            value_158 = local_t2p_l1323_d093f98300_156
                            value_159 = local_t2p_l1321_25514f801d_147
                            value_160 = local_t2p_l1322_756a391089_152
                            value_161 = local_t2p_l1313_2e9ecc8816_78
                            value_162 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_161, True)
                            value_163 = _Cell(value_162)
                            value_164 = local_t2p_l1312_27ee713011_59._value if not local_t2p_l1312_27ee713011_59._state else local_t2p_l1312_27ee713011_59.get()
                            value_165 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_164, True)
                            value_166 = _Cell(value_165)
                            value_167 = _Vector([value_163, value_166], 2)
                            local_t2p_l1324_4e4b2a8f03_167 = _Cell(value_167)
                            value_169 = local_t2p_l1324_4e4b2a8f03_167
                            value_170 = value_169
                            value_171 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_158, value_159, value_160, value_170, True)
                            value_172 = value_171
                            raise _Continue()
                        else:
                            pass
                        value_173 = local_t2p_l1304_72c49bd72d_4
                        value_174 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_173, "issues", True)
                        local_t2p_l1325_1b71715160_174 = value_174
                        value_176 = local_t2p_l1325_1b71715160_174
                        value_177 = "push"
                        value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_177,))
                        value_179 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_176, value_178, True)
                        local_t2p_l1326_d8536add1b_179 = value_179
                        value_181 = local_t2p_l1325_1b71715160_174
                        value_182 = local_t2p_l1326_d8536add1b_179
                        value_183 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_181, value_182, True)
                        local_t2p_l1327_535037eea0_183 = value_183
                        value_185 = local_t2p_l1327_535037eea0_183
                        value_186 = local_t2p_l1325_1b71715160_174
                        value_187 = local_t2p_l1326_d8536add1b_179
                        value_188 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        local_t2p_l1328_df27689e03_188 = value_188
                        value_190 = local_t2p_l1328_df27689e03_188
                        value_191 = "custom"
                        value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_191,))
                        value_193 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_190, "code", value_192, True)
                        value_194 = local_t2p_l1328_df27689e03_188
                        value_195 = "Array items must be unique: element at index "
                        value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_195,))
                        value_197 = local_t2p_l1312_27ee713011_59._value if not local_t2p_l1312_27ee713011_59._state else local_t2p_l1312_27ee713011_59.get()
                        value_198 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_197, True)
                        value_199 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_198, True)
                        value_200 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_196, value_199, True)
                        value_201 = " duplicates the one at index "
                        value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_201,))
                        value_203 = local_t2p_l1314_037bf3f312_80
                        value_204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_203, True)
                        value_205 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_204, True)
                        value_206 = ""
                        value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_206,))
                        value_208 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_205, value_207, True)
                        value_209 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_202, value_208, True)
                        value_210 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_200, value_209, True)
                        value_211 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_194, "message", value_210, True)
                        value_212 = local_t2p_l1328_df27689e03_188
                        value_213 = local_t2p_l1305_e2e8581b30_6
                        value_214 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_213, True)
                        value_215 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_212, "input", value_214, True)
                        value_216 = local_t2p_l1328_df27689e03_188
                        value_217 = local_t2p_l1312_27ee713011_59._value if not local_t2p_l1312_27ee713011_59._state else local_t2p_l1312_27ee713011_59.get()
                        value_218 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_217, True)
                        value_219 = _Cell(value_218)
                        value_220 = _Vector([value_219], 1)
                        local_t2p_l1329_27b9b079a7_220 = _Cell(value_220)
                        value_222 = local_t2p_l1329_27b9b079a7_220
                        value_223 = value_222
                        value_224 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_223, True)
                        value_225 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_216, "path", value_224, True)
                        value_226 = local_t2p_l1328_df27689e03_188
                        value_227 = True
                        value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_227,))
                        value_229 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_226, "continue", value_228, True)
                        value_230 = local_t2p_l1328_df27689e03_188
                        value_231 = value_230
                        value_232 = _Cell(value_231)
                        value_233 = _Vector([value_232], 1)
                        local_t2p_l1330_c9453930cf_233 = _Cell(value_233)
                        value_235 = local_t2p_l1330_c9453930cf_233
                        value_236 = value_235
                        value_237 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_185, value_186, value_187, value_236, True)
                        value_238 = value_237
                    value_77()
                except _Continue:
                    pass
                except _Break:
                    break
                try:
                    def value_239():
                        nonlocal local_t2p_l1300_e1827f414e_0, local_t2p_l1304_72c49bd72d_4
                        value_240 = local_t2p_l1312_27ee713011_59._value if not local_t2p_l1312_27ee713011_59._state else local_t2p_l1312_27ee713011_59.get()
                        value_241 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_240, True)
                        local_t2p_l1312_27ee713011_59._value = value_241
                        local_t2p_l1312_27ee713011_59._state = 0
                        value_242 = local_t2p_l1312_27ee713011_59._value if not local_t2p_l1312_27ee713011_59._state else local_t2p_l1312_27ee713011_59.get()
                        value_243 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_242, "i", True)
                        value_244 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_243, True)
                        local_t2p_l1331_4485f46601_244 = value_244
                        value_246 = local_t2p_l1331_4485f46601_244
                        value_247 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_246, 1.0, True)
                        local_t2p_l1332_d3a753b02b_247 = value_247
                        value_249 = local_t2p_l1312_27ee713011_59._value if not local_t2p_l1312_27ee713011_59._state else local_t2p_l1312_27ee713011_59.get()
                        value_250 = local_t2p_l1332_d3a753b02b_247
                        value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_249, value_250, True)
                        value_252 = local_t2p_l1331_4485f46601_244
                        value_253 = value_252
                    value_239()
                except _Continue:
                    continue
                except _Break:
                    break
        else:
            pass
        value_254 = local_t2p_l1300_e1827f414e_0
        value_255 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_254, "containsSchema", True)
        value_256 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_255, True)
        if value_256:
            value_257 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "minContains", False, True)
            local_t2p_l1333_9295fcca58_257 = value_257
            value_259 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ceiling", False, True)
            local_t2p_l1334_c303ee934b_259 = value_259
            value_261 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "matches", True, True)
            local_t2p_l1335_3202cb875a_261 = value_261
            value_263 = local_t2p_l1333_9295fcca58_257
            value_264 = local_t2p_l1300_e1827f414e_0
            value_265 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_264, "minContains", True)
            local_t2p_l1336_2c2947d66e_265 = value_265
            value_267 = local_t2p_l1336_2c2947d66e_265
            value_268 = value_267.tag
            value_269 = value_268 == 0
            value_270 = value_269
            if not value_269:
                value_271 = local_t2p_l1336_2c2947d66e_265
                value_272 = value_271.tag
                value_273 = value_272 == 1
                value_270 = value_273
            if value_270:
                value_275 = 1.0
                value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_275,))
                value_274 = value_276
            else:
                value_277 = local_t2p_l1336_2c2947d66e_265
                value_274 = value_277
            value_278 = value_274
            value_279 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_263, value_278, True)
            value_280 = local_t2p_l1334_c303ee934b_259
            value_281 = local_t2p_l1300_e1827f414e_0
            value_282 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_281, "maxContains", True)
            value_283 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            value_284 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_282, value_283, True)
            value_285 = not (value_284)
            value_286 = value_285
            value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_286,))
            value_288 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_287, True)
            if value_288:
                value_290 = local_t2p_l1300_e1827f414e_0
                value_291 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_290, "maxContains", True)
                value_292 = 1.0
                value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_292,))
                value_294 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_291, value_293, True)
                value_289 = value_294
            else:
                value_295 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
                value_296 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_295, "POSITIVE_INFINITY", True)
                value_289 = value_296
            value_297 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_280, value_289, True)
            value_298 = local_t2p_l1335_3202cb875a_261
            value_299 = 0.0
            value_300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_299,))
            value_301 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_298, value_300, True)
            value_302 = local_t2p_l1305_e2e8581b30_6
            value_303 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_302, True)
            value_304 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_303, True)
            local_t2p_l1337_2c99b6794c_304 = value_304
            value_306 = local_t2p_l1337_2c99b6794c_304
            value_307 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_306, 0.0, True)
            local_t2p_l1338_7ba322e636_307 = value_307
            value_309 = None
            try:
                try:
                    def value_311():
                        nonlocal local_t2p_l1300_e1827f414e_0, local_t2p_l1304_72c49bd72d_4, local_t2p_l1338_7ba322e636_307
                        while True:
                            value_312 = local_t2p_l1338_7ba322e636_307
                            value_313 = value_312 >= 0.0
                            value_314 = value_313
                            if not value_314:
                                break
                            try:
                                value_315 = local_t2p_l1337_2c99b6794c_304
                                value_316 = local_t2p_l1338_7ba322e636_307
                                value_317 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_315, value_316, True)
                                local_t2p_l1339_d829d05837_317 = value_317
                                value_319 = local_t2p_l1300_e1827f414e_0
                                value_320 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_319, "containsSchema", True)
                                local_t2p_l1340_856eb1152f_320 = value_320
                                value_322 = local_t2p_l1340_856eb1152f_320
                                value_323 = "safeParse"
                                value_324 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_323,))
                                value_325 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_322, value_324, True)
                                local_t2p_l1341_bd7abc058d_325 = value_325
                                value_327 = local_t2p_l1340_856eb1152f_320
                                value_328 = local_t2p_l1341_bd7abc058d_325
                                value_329 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_327, value_328, True)
                                local_t2p_l1342_ce08cb95c6_329 = value_329
                                value_331 = local_t2p_l1342_ce08cb95c6_329
                                value_332 = local_t2p_l1340_856eb1152f_320
                                value_333 = local_t2p_l1341_bd7abc058d_325
                                value_334 = local_t2p_l1339_d829d05837_317
                                value_335 = _Cell(value_334)
                                value_336 = _Vector([value_335], 1)
                                local_t2p_l1343_5f626a2bcc_336 = _Cell(value_336)
                                value_338 = local_t2p_l1343_5f626a2bcc_336
                                value_339 = value_338
                                value_340 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_331, value_332, value_333, value_339, True)
                                value_341 = value_340
                                value_342 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_341, "success", True)
                                local_t2p_l1344_a1f778db97_342 = value_342
                                value_344 = local_t2p_l1344_a1f778db97_342
                                value_345 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_344, True)
                                if value_345:
                                    value_347 = local_t2p_l1335_3202cb875a_261
                                    value_348 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_347, "matches", True)
                                    value_349 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_348, True)
                                    local_t2p_l1345_5857ac74f1_349 = value_349
                                    value_351 = local_t2p_l1345_5857ac74f1_349
                                    value_352 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_351, 1.0, True)
                                    local_t2p_l1346_ad29a86e6d_352 = value_352
                                    value_354 = local_t2p_l1335_3202cb875a_261
                                    value_355 = local_t2p_l1346_ad29a86e6d_352
                                    value_356 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_354, value_355, True)
                                    value_357 = local_t2p_l1346_ad29a86e6d_352
                                    value_358 = value_357
                                    value_359 = local_t2p_l1334_c303ee934b_259
                                    value_360 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_359, True)
                                    value_361 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_358, value_360, "Ge", True)
                                    value_362 = value_361
                                    value_363 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_362,))
                                    value_346 = value_363
                                else:
                                    value_364 = local_t2p_l1344_a1f778db97_342
                                    value_346 = value_364
                                value_365 = value_346
                                value_366 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_365, True)
                                if value_366:
                                    raise _Break()
                                else:
                                    pass
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_367 = local_t2p_l1337_2c99b6794c_304
                                value_368 = local_t2p_l1338_7ba322e636_307
                                value_369 = value_368 + 1.0
                                value_370 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_367, value_369, True)
                                local_t2p_l1338_7ba322e636_307 = value_370
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_311()
                except _Thrown as value_310:
                    if value_310.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l1347_9a48aa4f2f_370 = _Cell(value_310.value)
                        value_372 = None
                        try:
                            try:
                                def value_374():
                                    nonlocal local_t2p_l1300_e1827f414e_0, local_t2p_l1304_72c49bd72d_4, local_t2p_l1338_7ba322e636_307
                                    value_375 = local_t2p_l1337_2c99b6794c_304
                                    value_376 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_375, True)
                                value_374()
                            except _Thrown as value_373:
                                if value_373.type_key == "_exception_e18b50ad06c684":
                                    local_t2p_l1348_742556e8e3_376 = _Cell(value_373.value)
                                else:
                                    raise
                        except BaseException as value_373:
                            value_372 = value_373
                        if not isinstance(value_372, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_372):
                                    pass
                            except BaseException as value_373:
                                value_372 = value_373
                        if value_372 is not None:
                            raise value_372
                        value_378 = local_t2p_l1347_9a48aa4f2f_370._value if not local_t2p_l1347_9a48aa4f2f_370._state else local_t2p_l1347_9a48aa4f2f_370.get()
                        raise _Thrown("_exception_e18b50ad06c684", value_378, True)
                    else:
                        raise
            except BaseException as value_310:
                value_309 = value_310
            if not isinstance(value_309, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_309):
                        def value_379():
                            nonlocal local_t2p_l1300_e1827f414e_0, local_t2p_l1304_72c49bd72d_4, local_t2p_l1338_7ba322e636_307
                            value_380 = local_t2p_l1337_2c99b6794c_304
                            value_381 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_380, True)
                        value_379()
                except BaseException as value_310:
                    value_309 = value_310
            if value_309 is not None:
                raise value_309
            value_382 = local_t2p_l1335_3202cb875a_261
            value_383 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_382, True)
            value_384 = local_t2p_l1333_9295fcca58_257
            value_385 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_384, True)
            value_386 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_383, value_385, "Lt", True)
            value_387 = value_386
            value_388 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_387,))
            value_389 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_388, True)
            if value_389:
                value_390 = local_t2p_l1304_72c49bd72d_4
                value_391 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_390, "issues", True)
                local_t2p_l1349_ff749b0420_391 = value_391
                value_393 = local_t2p_l1349_ff749b0420_391
                value_394 = "push"
                value_395 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_394,))
                value_396 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_393, value_395, True)
                local_t2p_l1350_ddfdc68450_396 = value_396
                value_398 = local_t2p_l1349_ff749b0420_391
                value_399 = local_t2p_l1350_ddfdc68450_396
                value_400 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_398, value_399, True)
                local_t2p_l1351_23c3010850_400 = value_400
                value_402 = local_t2p_l1351_23c3010850_400
                value_403 = local_t2p_l1349_ff749b0420_391
                value_404 = local_t2p_l1350_ddfdc68450_396
                def value_405():
                    nonlocal local_t2p_l1300_e1827f414e_0, local_t2p_l1304_72c49bd72d_4
                    value_406 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                    local_t2p_l1352_e7558644dc_406 = value_406
                    value_408 = local_t2p_l1352_e7558644dc_406
                    value_409 = "custom"
                    value_410 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_409,))
                    value_411 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_408, "code", value_410, True)
                    value_412 = local_t2p_l1352_e7558644dc_406
                    value_413 = "Array must contain at least "
                    value_414 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_413,))
                    value_415 = local_t2p_l1333_9295fcca58_257
                    value_416 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_415, True)
                    value_417 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_416, True)
                    value_418 = " matching "
                    value_419 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_418,))
                    value_420 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_417, value_419, True)
                    value_421 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_414, value_420, True)
                    def value_422():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_1bf7917af486.fn____npm_cache_packages_e149b34141797f1bdf_f52c7524e3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_422()
                        return _Function(unit_1bf7917af486.fn____npm_cache_packages_e149b34141797f1bdf_f52c7524e3, invoke, clone, state._function_code(unit_1bf7917af486.fn____npm_cache_packages_e149b34141797f1bdf_f52c7524e3), (state, ))
                    value_423 = value_422()
                    value_424 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:8789", "plural", 1.0, "function plural(n) {\n    return n === 1 ? \"element\" : \"elements\";\n}", True, True, value_423, True)
                    value_425 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_426 = local_t2p_l1333_9295fcca58_257
                    value_427 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_426, True)
                    value_428 = _Cell(value_427)
                    value_429 = _Vector([value_428], 1)
                    local_t2p_l1353_bd557e7b70_429 = _Cell(value_429)
                    value_431 = local_t2p_l1353_bd557e7b70_429
                    value_432 = value_431
                    value_433 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_424, value_425, value_432, "plural", True, True)
                    value_434 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_433, True)
                    value_435 = "; found "
                    value_436 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_435,))
                    value_437 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_434, value_436, True)
                    value_438 = local_t2p_l1335_3202cb875a_261
                    value_439 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_438, True)
                    value_440 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_439, True)
                    value_441 = ""
                    value_442 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_441,))
                    value_443 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_440, value_442, True)
                    value_444 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_437, value_443, True)
                    value_445 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_421, value_444, True)
                    value_446 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_412, "message", value_445, True)
                    value_447 = local_t2p_l1352_e7558644dc_406
                    value_448 = local_t2p_l1305_e2e8581b30_6
                    value_449 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_448, True)
                    value_450 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_447, "input", value_449, True)
                    value_451 = local_t2p_l1352_e7558644dc_406
                    value_452 = True
                    value_453 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_452,))
                    value_454 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_451, "continue", value_453, True)
                    value_455 = local_t2p_l1352_e7558644dc_406
                    value_456 = value_455
                    value_457 = _Cell(value_456)
                    value_458 = _Vector([value_457], 1)
                    local_t2p_l1354_a2d2b0bb8e_458 = _Cell(value_458)
                    value_460 = local_t2p_l1354_a2d2b0bb8e_458
                    value_461 = value_460
                    return value_461
                value_462 = value_405()
                value_463 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_402, value_403, value_404, value_462, True)
                value_464 = value_463
            else:
                pass
            value_465 = local_t2p_l1300_e1827f414e_0
            value_466 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_465, "maxContains", True)
            value_467 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            value_468 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_466, value_467, True)
            value_469 = not (value_468)
            value_470 = value_469
            value_471 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_470,))
            local_t2p_l1355_cc238665f7_471 = value_471
            value_473 = local_t2p_l1355_cc238665f7_471
            value_474 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_473, True)
            if value_474:
                value_476 = local_t2p_l1335_3202cb875a_261
                value_477 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_476, True)
                value_478 = local_t2p_l1300_e1827f414e_0
                value_479 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_478, "maxContains", True)
                value_480 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_477, value_479, "Gt", True)
                value_481 = value_480
                value_482 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_481,))
                value_475 = value_482
            else:
                value_483 = local_t2p_l1355_cc238665f7_471
                value_475 = value_483
            value_484 = value_475
            value_485 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_484, True)
            if value_485:
                value_486 = local_t2p_l1304_72c49bd72d_4
                value_487 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_486, "issues", True)
                local_t2p_l1356_f950d85c5f_487 = value_487
                value_489 = local_t2p_l1356_f950d85c5f_487
                value_490 = "push"
                value_491 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_490,))
                value_492 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_489, value_491, True)
                local_t2p_l1357_64ca0be185_492 = value_492
                value_494 = local_t2p_l1356_f950d85c5f_487
                value_495 = local_t2p_l1357_64ca0be185_492
                value_496 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_494, value_495, True)
                local_t2p_l1358_38189c236d_496 = value_496
                value_498 = local_t2p_l1358_38189c236d_496
                value_499 = local_t2p_l1356_f950d85c5f_487
                value_500 = local_t2p_l1357_64ca0be185_492
                def value_501():
                    nonlocal local_t2p_l1300_e1827f414e_0, local_t2p_l1304_72c49bd72d_4
                    value_502 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                    local_t2p_l1359_dba9e304f4_502 = value_502
                    value_504 = local_t2p_l1359_dba9e304f4_502
                    value_505 = "custom"
                    value_506 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_505,))
                    value_507 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_504, "code", value_506, True)
                    value_508 = local_t2p_l1359_dba9e304f4_502
                    value_509 = "Array must contain at most "
                    value_510 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_509,))
                    value_511 = local_t2p_l1300_e1827f414e_0
                    value_512 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_511, "maxContains", True)
                    value_513 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_512, True)
                    value_514 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_510, value_513, True)
                    value_515 = " matching "
                    value_516 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_515,))
                    def value_517():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_1bf7917af486.fn____npm_cache_packages_e149b34141797f1bdf_f52c7524e3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_517()
                        return _Function(unit_1bf7917af486.fn____npm_cache_packages_e149b34141797f1bdf_f52c7524e3, invoke, clone, state._function_code(unit_1bf7917af486.fn____npm_cache_packages_e149b34141797f1bdf_f52c7524e3), (state, ))
                    value_518 = value_517()
                    value_519 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:8789", "plural", 1.0, "function plural(n) {\n    return n === 1 ? \"element\" : \"elements\";\n}", True, True, value_518, True)
                    value_520 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_521 = local_t2p_l1300_e1827f414e_0
                    value_522 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_521, "maxContains", True)
                    value_523 = _Cell(value_522)
                    value_524 = _Vector([value_523], 1)
                    local_t2p_l1360_d60e91241d_524 = _Cell(value_524)
                    value_526 = local_t2p_l1360_d60e91241d_524
                    value_527 = value_526
                    value_528 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_519, value_520, value_527, "plural", True, True)
                    value_529 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_528, True)
                    value_530 = ""
                    value_531 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_530,))
                    value_532 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_529, value_531, True)
                    value_533 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_516, value_532, True)
                    value_534 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_514, value_533, True)
                    value_535 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_508, "message", value_534, True)
                    value_536 = local_t2p_l1359_dba9e304f4_502
                    value_537 = local_t2p_l1305_e2e8581b30_6
                    value_538 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_537, True)
                    value_539 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_536, "input", value_538, True)
                    value_540 = local_t2p_l1359_dba9e304f4_502
                    value_541 = True
                    value_542 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_541,))
                    value_543 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_540, "continue", value_542, True)
                    value_544 = local_t2p_l1359_dba9e304f4_502
                    value_545 = value_544
                    value_546 = _Cell(value_545)
                    value_547 = _Vector([value_546], 1)
                    local_t2p_l1361_81e2d0bbaa_547 = _Cell(value_547)
                    value_549 = local_t2p_l1361_81e2d0bbaa_547
                    value_550 = value_549
                    return value_550
                value_551 = value_501()
                value_552 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_498, value_499, value_500, value_551, True)
                value_553 = value_552
            else:
                pass
        else:
            pass
        value_554 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_554)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee = False
def fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee(state, local_t2p_l1367_ce48224e42_0, local_t2p_l1368_9f37d3b063_1, local_t2p_l1369_e6ab000651_2, local_t2p_l1370_e51ccdc48c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee"
    if not _by_value:
        local_t2p_l1367_ce48224e42_0 = local_t2p_l1367_ce48224e42_0._value if not local_t2p_l1367_ce48224e42_0._state else local_t2p_l1367_ce48224e42_0.get()
        local_t2p_l1368_9f37d3b063_1 = local_t2p_l1368_9f37d3b063_1._value if not local_t2p_l1368_9f37d3b063_1._state else local_t2p_l1368_9f37d3b063_1.get()
        local_t2p_l1370_e51ccdc48c_3 = local_t2p_l1370_e51ccdc48c_3._value if not local_t2p_l1370_e51ccdc48c_3._state else local_t2p_l1370_e51ccdc48c_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee, unit_51fda80c043a, unit_c6e5a6d30bd6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_c as unit_c6e5a6d30bd6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee = True
    try:
        value_5 = local_t2p_l1368_9f37d3b063_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1370_e51ccdc48c_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1367_ce48224e42_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1370_e51ccdc48c_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1370_e51ccdc48c_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_c6e5a6d30bd6.fn____npm_cache_packages_e149b34141797f1bdf_bf24811ae5(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fa3620bc4c = False
def fn____npm_cache_packages_e149b34141797f1bdf_fa3620bc4c(state, local_t2p_l1564_e5776ec7dd_0, local_t2p_l1565_1c867710b4_1, local_t2p_l1566_95039040d1_2, local_t2p_l1567_78e24b75a8_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fa3620bc4c"
    if not _by_value:
        local_t2p_l1564_e5776ec7dd_0 = local_t2p_l1564_e5776ec7dd_0._value if not local_t2p_l1564_e5776ec7dd_0._state else local_t2p_l1564_e5776ec7dd_0.get()
        local_t2p_l1565_1c867710b4_1 = local_t2p_l1565_1c867710b4_1._value if not local_t2p_l1565_1c867710b4_1._state else local_t2p_l1565_1c867710b4_1.get()
        local_t2p_l1567_78e24b75a8_3 = local_t2p_l1567_78e24b75a8_3._value if not local_t2p_l1567_78e24b75a8_3._state else local_t2p_l1567_78e24b75a8_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa3620bc4c, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa3620bc4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa3620bc4c = True
    try:
        value_5 = local_t2p_l1565_1c867710b4_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1567_78e24b75a8_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1564_e5776ec7dd_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1567_78e24b75a8_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1567_78e24b75a8_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn____npm_cache_packages_e149b34141797f1bdf_9cc30317e4(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value
