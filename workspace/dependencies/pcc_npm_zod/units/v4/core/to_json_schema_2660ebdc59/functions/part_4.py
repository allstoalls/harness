# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_c1753034f1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c1753034f1(state, local_t2p_l268_7121389634_0, local_t2p_l269_2fffba3d24_1, local_t2p_l270_e75ef8568a_2, local_t2p_l271_bf8de92c10_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c1753034f1"
    if not _by_value:
        local_t2p_l271_bf8de92c10_3 = local_t2p_l271_bf8de92c10_3._value if not local_t2p_l271_bf8de92c10_3._state else local_t2p_l271_bf8de92c10_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c1753034f1, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_d9bfb981a530, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c1753034f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_f as unit_d9bfb981a530
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c1753034f1 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "options", False, True)
        local_t2p_l272_de3e04135b_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "types", False, True)
        local_t2p_l273_599ca134c8_7 = value_7
        value_9 = local_t2p_l272_de3e04135b_5
        value_10 = local_t2p_l271_bf8de92c10_3
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "anyOf", True)
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_11, True)
        value_13 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
        local_t2p_l274_814c01004e_13 = value_13
        value_15 = local_t2p_l274_814c01004e_13
        value_16 = "isArray"
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_15, value_17, True)
        local_t2p_l275_13f950b6f8_18 = value_18
        value_20 = local_t2p_l274_814c01004e_13
        value_21 = local_t2p_l275_13f950b6f8_18
        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_20, value_21, True)
        local_t2p_l276_55f02fefb6_22 = value_22
        value_24 = local_t2p_l276_55f02fefb6_22
        value_25 = local_t2p_l274_814c01004e_13
        value_26 = local_t2p_l275_13f950b6f8_18
        value_27 = local_t2p_l272_de3e04135b_5
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27, True)
        value_29 = _Cell(value_28)
        value_30 = _Vector([value_29], 1)
        local_t2p_l277_0aa4415d08_30 = _Cell(value_30)
        value_32 = local_t2p_l277_0aa4415d08_30
        value_33 = value_32
        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_24, value_25, value_26, value_33, True)
        value_35 = value_34
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_35, True)
        value_37 = not (value_36)
        value_38 = value_37
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
        local_t2p_l278_ed361bf816_39 = _Cell(value_39)
        while True:
            value_41 = True
            if not value_41:
                break
            try:
                value_42 = local_t2p_l278_ed361bf816_39._value if not local_t2p_l278_ed361bf816_39._state else local_t2p_l278_ed361bf816_39.get()
                value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_42, True)
                value_44 = not (value_43)
                if value_44:
                    def value_45():
                        nonlocal local_t2p_l271_bf8de92c10_3
                        value_46 = local_t2p_l272_de3e04135b_5
                        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
                        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_47, "length", True)
                        value_49 = 0.0
                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_49,))
                        value_51 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_48, value_50, True)
                        value_52 = value_51
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_52,))
                        local_t2p_l278_ed361bf816_39._value = value_53
                        local_t2p_l278_ed361bf816_39._state = 0
                    value_45()
                else:
                    def value_54():
                        nonlocal local_t2p_l271_bf8de92c10_3
                        raise _Break()
                    value_54()
                value_55 = local_t2p_l278_ed361bf816_39._value if not local_t2p_l278_ed361bf816_39._state else local_t2p_l278_ed361bf816_39.get()
                value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_55, True)
                value_57 = not (value_56)
                if value_57:
                    def value_58():
                        nonlocal local_t2p_l271_bf8de92c10_3
                        value_59 = local_t2p_l271_bf8de92c10_3
                        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "type", True)
                        value_61 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
                        value_62 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_60, value_61, True)
                        value_63 = not (value_62)
                        value_64 = value_63
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_64,))
                        local_t2p_l278_ed361bf816_39._value = value_65
                        local_t2p_l278_ed361bf816_39._state = 0
                    value_58()
                else:
                    def value_66():
                        nonlocal local_t2p_l271_bf8de92c10_3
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
        value_67 = local_t2p_l278_ed361bf816_39._value if not local_t2p_l278_ed361bf816_39._state else local_t2p_l278_ed361bf816_39.get()
        value_68 = value_67
        value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_68, True)
        if value_69:
            value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_70)
        else:
            pass
        value_71 = local_t2p_l273_599ca134c8_7
        value_72 = _Vector([], 0)
        local_t2p_l279_6d31a1df08_72 = _Cell(value_72)
        value_74 = local_t2p_l279_6d31a1df08_72
        value_75 = value_74
        value_76 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_75, True)
        value_77 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_71, value_76, True)
        value_78 = local_t2p_l272_de3e04135b_5
        value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78, True)
        value_80 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_79, True)
        local_t2p_l280_ccb2842d97_80 = value_80
        value_82 = local_t2p_l280_ccb2842d97_80
        value_83 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_82, 0.0, True)
        local_t2p_l281_864fd093f5_83 = value_83
        value_85 = None
        try:
            try:
                while True:
                    value_87 = local_t2p_l281_864fd093f5_83
                    value_88 = value_87 >= 0.0
                    value_89 = value_88
                    if not value_89:
                        break
                    try:
                        def value_90():
                            nonlocal local_t2p_l271_bf8de92c10_3, local_t2p_l281_864fd093f5_83
                            value_91 = local_t2p_l280_ccb2842d97_80
                            value_92 = local_t2p_l281_864fd093f5_83
                            value_93 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_91, value_92, True)
                            local_t2p_l282_eccd916f33_93 = value_93
                            value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "keys", False, True)
                            local_t2p_l283_a60f7df81f_95 = value_95
                            value_97 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "type", False, True)
                            local_t2p_l284_dfa7d30a39_97 = value_97
                            value_99 = local_t2p_l282_eccd916f33_93
                            value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_99, True)
                            value_101 = not (value_100)
                            value_102 = value_101
                            value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_102,))
                            local_t2p_l285_2425caa580_103 = value_103
                            value_105 = local_t2p_l285_2425caa580_103
                            value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_105, True)
                            if value_106:
                                value_108 = local_t2p_l285_2425caa580_103
                                value_107 = value_108
                            else:
                                value_109 = local_t2p_l282_eccd916f33_93
                                value_110 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_109, True)
                                value_111 = value_110
                                value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
                                value_113 = "object"
                                value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
                                value_115 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_112, value_114, True)
                                value_116 = not (value_115)
                                value_117 = value_116
                                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_117,))
                                value_107 = value_118
                            value_119 = value_107
                            value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_119, True)
                            if value_120:
                                value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                raise _Return(value_121)
                            else:
                                pass
                            def value_122():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_4ba506a880(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_122()
                                return _Function(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_4ba506a880, invoke, clone, state._function_code(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_4ba506a880), (state, ))
                            value_123 = value_122()
                            value_124 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:11044", "compactTypeUnion", 1.0, "function compactTypeUnion(schema) {\n    const options = schema.anyOf;\n    if (!Array.isArray(options) || options.length === 0 || schema.type !== undefined)\n        return;\n    const types = [];\n    for (const option of options) {\n        if (!option || typeof option !== \"object\")\n            return;\n        // A branch that is itself a compactible union folds into this one — nested `anyOf` and a flat `type` array say the same thing. Compacting it first also makes the result independent of the order this pass walks the seen map in.\n        compactTypeUnion(option);\n        const keys = Object.keys(option);\n        if (keys.length !== 1 || keys[0] !== \"type\")\n            return;\n        const type = option.type;\n        for (const member of Array.isArray(type) ? type : [type]) {\n            if (typeof member !== \"string\")\n                return;\n            if (!types.includes(member))\n                types.push(member);\n        }\n    }\n    delete schema.anyOf;\n    // A `type` array must be non-empty and unique (metaschema); a single member is spelled as a bare string.\n    schema.type = types.length === 1 ? types[0] : types;\n}", True, True, value_123, True)
                            value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_126 = local_t2p_l282_eccd916f33_93
                            value_127 = _Cell(value_126)
                            value_128 = _Vector([value_127], 1)
                            local_t2p_l286_8dc26dbca8_128 = _Cell(value_128)
                            value_130 = local_t2p_l286_8dc26dbca8_128
                            value_131 = value_130
                            value_132 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_124, value_125, value_131, "compactTypeUnion", True, True)
                            value_133 = local_t2p_l283_a60f7df81f_95
                            value_134 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                            local_t2p_l287_01dde00aec_134 = value_134
                            value_136 = local_t2p_l287_01dde00aec_134
                            value_137 = "keys"
                            value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
                            value_139 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_136, value_138, True)
                            local_t2p_l288_8122bdc4d3_139 = value_139
                            value_141 = local_t2p_l287_01dde00aec_134
                            value_142 = local_t2p_l288_8122bdc4d3_139
                            value_143 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_141, value_142, True)
                            local_t2p_l289_4cb4af9464_143 = value_143
                            value_145 = local_t2p_l289_4cb4af9464_143
                            value_146 = local_t2p_l287_01dde00aec_134
                            value_147 = local_t2p_l288_8122bdc4d3_139
                            value_148 = local_t2p_l282_eccd916f33_93
                            value_149 = _Cell(value_148)
                            value_150 = _Vector([value_149], 1)
                            local_t2p_l290_3751000242_150 = _Cell(value_150)
                            value_152 = local_t2p_l290_3751000242_150
                            value_153 = value_152
                            value_154 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_145, value_146, value_147, value_153, True)
                            value_155 = value_154
                            value_156 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_133, value_155, True)
                            value_157 = local_t2p_l283_a60f7df81f_95
                            value_158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_157, True)
                            value_159 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_158, "length", True)
                            value_160 = 1.0
                            value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_160,))
                            value_162 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_159, value_161, True)
                            value_163 = not (value_162)
                            value_164 = value_163
                            value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_164,))
                            local_t2p_l291_5809a249c8_165 = value_165
                            value_167 = local_t2p_l291_5809a249c8_165
                            value_168 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_167, True)
                            if value_168:
                                value_170 = local_t2p_l291_5809a249c8_165
                                value_169 = value_170
                            else:
                                value_171 = local_t2p_l283_a60f7df81f_95
                                value_172 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_171, True)
                                value_173 = 0.0
                                value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_173,))
                                value_175 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_172, value_174, True)
                                value_176 = "type"
                                value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_176,))
                                value_178 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_175, value_177, True)
                                value_179 = not (value_178)
                                value_180 = value_179
                                value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_180,))
                                value_169 = value_181
                            value_182 = value_169
                            value_183 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_182, True)
                            if value_183:
                                value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                raise _Return(value_184)
                            else:
                                pass
                            value_185 = local_t2p_l284_dfa7d30a39_97
                            value_186 = local_t2p_l282_eccd916f33_93
                            value_187 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_186, "type", True)
                            value_188 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_185, value_187, True)
                            value_189 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
                            local_t2p_l292_88a9b18506_189 = value_189
                            value_191 = local_t2p_l292_88a9b18506_189
                            value_192 = "isArray"
                            value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_192,))
                            value_194 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_191, value_193, True)
                            local_t2p_l293_f687b2b006_194 = value_194
                            value_196 = local_t2p_l292_88a9b18506_189
                            value_197 = local_t2p_l293_f687b2b006_194
                            value_198 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_196, value_197, True)
                            local_t2p_l294_45012bf809_198 = value_198
                            value_200 = local_t2p_l294_45012bf809_198
                            value_201 = local_t2p_l292_88a9b18506_189
                            value_202 = local_t2p_l293_f687b2b006_194
                            value_203 = local_t2p_l284_dfa7d30a39_97
                            value_204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_203, True)
                            value_205 = _Cell(value_204)
                            value_206 = _Vector([value_205], 1)
                            local_t2p_l295_2000fa4f39_206 = _Cell(value_206)
                            value_208 = local_t2p_l295_2000fa4f39_206
                            value_209 = value_208
                            value_210 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_200, value_201, value_202, value_209, True)
                            value_211 = value_210
                            value_212 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_211, True)
                            if value_212:
                                value_214 = local_t2p_l284_dfa7d30a39_97
                                value_215 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_214, True)
                                value_213 = value_215
                            else:
                                value_216 = local_t2p_l284_dfa7d30a39_97
                                value_217 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_216, True)
                                value_218 = _Cell(value_217)
                                value_219 = _Vector([value_218], 1)
                                local_t2p_l296_e9b6d1fa5b_219 = _Cell(value_219)
                                value_221 = local_t2p_l296_e9b6d1fa5b_219
                                value_222 = value_221
                                value_223 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_222, True)
                                value_213 = value_223
                            value_224 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_213, True)
                            local_t2p_l297_2848b409cc_224 = value_224
                            value_226 = local_t2p_l297_2848b409cc_224
                            value_227 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_226, 0.0, True)
                            local_t2p_l298_485020c907_227 = value_227
                            value_229 = None
                            try:
                                try:
                                    while True:
                                        value_231 = local_t2p_l298_485020c907_227
                                        value_232 = value_231 >= 0.0
                                        value_233 = value_232
                                        if not value_233:
                                            break
                                        try:
                                            value_234 = local_t2p_l297_2848b409cc_224
                                            value_235 = local_t2p_l298_485020c907_227
                                            value_236 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_234, value_235, True)
                                            local_t2p_l299_75376850f1_236 = value_236
                                            value_238 = local_t2p_l299_75376850f1_236
                                            value_239 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_238, True)
                                            value_240 = value_239
                                            value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_240,))
                                            value_242 = "string"
                                            value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_242,))
                                            value_244 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_241, value_243, True)
                                            value_245 = not (value_244)
                                            value_246 = value_245
                                            value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_246,))
                                            value_248 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_247, True)
                                            if value_248:
                                                def value_249():
                                                    nonlocal local_t2p_l271_bf8de92c10_3, local_t2p_l281_864fd093f5_83, local_t2p_l298_485020c907_227
                                                    value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    raise _Return(value_250)
                                                value_249()
                                            else:
                                                pass
                                            def value_251():
                                                nonlocal local_t2p_l271_bf8de92c10_3, local_t2p_l281_864fd093f5_83, local_t2p_l298_485020c907_227
                                                value_252 = local_t2p_l273_599ca134c8_7
                                                value_253 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_252, True)
                                                local_t2p_l300_5837fcac6d_253 = value_253
                                                value_255 = local_t2p_l300_5837fcac6d_253
                                                value_256 = "includes"
                                                value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_256,))
                                                value_258 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_255, value_257, True)
                                                local_t2p_l301_ffbfeb1fe0_258 = value_258
                                                value_260 = local_t2p_l300_5837fcac6d_253
                                                value_261 = local_t2p_l301_ffbfeb1fe0_258
                                                value_262 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_260, value_261, True)
                                                local_t2p_l302_10e8864d93_262 = value_262
                                                value_264 = local_t2p_l302_10e8864d93_262
                                                value_265 = local_t2p_l300_5837fcac6d_253
                                                value_266 = local_t2p_l301_ffbfeb1fe0_258
                                                value_267 = local_t2p_l299_75376850f1_236
                                                value_268 = _Cell(value_267)
                                                value_269 = _Vector([value_268], 1)
                                                local_t2p_l303_3e82642130_269 = _Cell(value_269)
                                                value_271 = local_t2p_l303_3e82642130_269
                                                value_272 = value_271
                                                value_273 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_264, value_265, value_266, value_272, True)
                                                value_274 = value_273
                                                return value_274
                                            value_275 = value_251()
                                            value_276 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_275, True)
                                            value_277 = not (value_276)
                                            value_278 = value_277
                                            value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_278,))
                                            value_280 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_279, True)
                                            if value_280:
                                                def value_281():
                                                    nonlocal local_t2p_l271_bf8de92c10_3, local_t2p_l281_864fd093f5_83, local_t2p_l298_485020c907_227
                                                    value_282 = local_t2p_l273_599ca134c8_7
                                                    value_283 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_282, True)
                                                    local_t2p_l304_f7bf752b09_283 = value_283
                                                    value_285 = local_t2p_l304_f7bf752b09_283
                                                    value_286 = "push"
                                                    value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_286,))
                                                    value_288 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_285, value_287, True)
                                                    local_t2p_l305_b60955803d_288 = value_288
                                                    value_290 = local_t2p_l304_f7bf752b09_283
                                                    value_291 = local_t2p_l305_b60955803d_288
                                                    value_292 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_290, value_291, True)
                                                    local_t2p_l306_e215249c92_292 = value_292
                                                    value_294 = local_t2p_l306_e215249c92_292
                                                    value_295 = local_t2p_l304_f7bf752b09_283
                                                    value_296 = local_t2p_l305_b60955803d_288
                                                    value_297 = local_t2p_l299_75376850f1_236
                                                    value_298 = _Cell(value_297)
                                                    value_299 = _Vector([value_298], 1)
                                                    local_t2p_l307_165bfd6498_299 = _Cell(value_299)
                                                    value_301 = local_t2p_l307_165bfd6498_299
                                                    value_302 = value_301
                                                    value_303 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_294, value_295, value_296, value_302, True)
                                                    value_304 = value_303
                                                value_281()
                                            else:
                                                pass
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            value_305 = local_t2p_l297_2848b409cc_224
                                            value_306 = local_t2p_l298_485020c907_227
                                            value_307 = value_306 + 1.0
                                            value_308 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_305, value_307, True)
                                            local_t2p_l298_485020c907_227 = value_308
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                                except _Thrown as value_230:
                                    if value_230.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l308_3e54626ab3_308 = _Cell(value_230.value)
                                        value_310 = None
                                        try:
                                            try:
                                                def value_312():
                                                    nonlocal local_t2p_l271_bf8de92c10_3, local_t2p_l281_864fd093f5_83, local_t2p_l298_485020c907_227
                                                    value_313 = local_t2p_l297_2848b409cc_224
                                                    value_314 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_313, True)
                                                value_312()
                                            except _Thrown as value_311:
                                                if value_311.type_key == "_exception_e18b50ad06c684":
                                                    local_t2p_l309_1a90556cb8_314 = _Cell(value_311.value)
                                                else:
                                                    raise
                                        except BaseException as value_311:
                                            value_310 = value_311
                                        if not isinstance(value_310, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_310):
                                                    pass
                                            except BaseException as value_311:
                                                value_310 = value_311
                                        if value_310 is not None:
                                            raise value_310
                                        value_316 = local_t2p_l308_3e54626ab3_308._value if not local_t2p_l308_3e54626ab3_308._state else local_t2p_l308_3e54626ab3_308.get()
                                        raise _Thrown("_exception_e18b50ad06c684", value_316, True)
                                    else:
                                        raise
                            except BaseException as value_230:
                                value_229 = value_230
                            if not isinstance(value_229, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_229):
                                        value_317 = local_t2p_l297_2848b409cc_224
                                        value_318 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_317, True)
                                except BaseException as value_230:
                                    value_229 = value_230
                            if value_229 is not None:
                                raise value_229
                        value_90()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_319():
                            nonlocal local_t2p_l271_bf8de92c10_3, local_t2p_l281_864fd093f5_83
                            value_320 = local_t2p_l280_ccb2842d97_80
                            value_321 = local_t2p_l281_864fd093f5_83
                            value_322 = value_321 + 1.0
                            value_323 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_320, value_322, True)
                            local_t2p_l281_864fd093f5_83 = value_323
                        value_319()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_86:
                if value_86.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l310_3975a271aa_323 = _Cell(value_86.value)
                    value_325 = None
                    try:
                        try:
                            def value_327():
                                nonlocal local_t2p_l271_bf8de92c10_3, local_t2p_l281_864fd093f5_83
                                value_328 = local_t2p_l280_ccb2842d97_80
                                value_329 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_328, True)
                            value_327()
                        except _Thrown as value_326:
                            if value_326.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l311_53ad2dc0e0_329 = _Cell(value_326.value)
                            else:
                                raise
                    except BaseException as value_326:
                        value_325 = value_326
                    if not isinstance(value_325, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_325):
                                pass
                        except BaseException as value_326:
                            value_325 = value_326
                    if value_325 is not None:
                        raise value_325
                    value_331 = local_t2p_l310_3975a271aa_323._value if not local_t2p_l310_3975a271aa_323._state else local_t2p_l310_3975a271aa_323.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_331, True)
                else:
                    raise
        except BaseException as value_86:
            value_85 = value_86
        if not isinstance(value_85, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_85):
                    value_332 = local_t2p_l280_ccb2842d97_80
                    value_333 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_332, True)
            except BaseException as value_86:
                value_85 = value_86
        if value_85 is not None:
            raise value_85
        value_334 = local_t2p_l271_bf8de92c10_3
        value_335 = "anyOf"
        value_336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_335,))
        value_337 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_334, value_336, True, True)
        value_338 = value_337
        value_339 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_338,))
        value_340 = local_t2p_l271_bf8de92c10_3
        local_t2p_l312_ab6f8b126c_340 = value_340
        value_342 = "type"
        value_343 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_342,))
        local_t2p_l313_f74b5ddcdd_343 = value_343
        value_345 = local_t2p_l273_599ca134c8_7
        value_346 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_345, True)
        value_347 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_346, "length", True)
        value_348 = 1.0
        value_349 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_348,))
        value_350 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_347, value_349, True)
        value_351 = value_350
        value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_351,))
        value_353 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_352, True)
        if value_353:
            value_355 = local_t2p_l273_599ca134c8_7
            value_356 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_355, True)
            value_357 = 0.0
            value_358 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_357,))
            value_359 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_356, value_358, True)
            value_354 = value_359
        else:
            value_360 = local_t2p_l273_599ca134c8_7
            value_361 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_360, True)
            value_354 = value_361
        local_t2p_l314_1c638b37ab_361 = value_354
        value_363 = local_t2p_l312_ab6f8b126c_340
        value_364 = local_t2p_l313_f74b5ddcdd_343
        value_365 = local_t2p_l314_1c638b37ab_361
        value_366 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_363, value_364, value_365, True, True)
        value_367 = local_t2p_l314_1c638b37ab_361
        value_368 = value_367
        value_369 = value_368
        value_370 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_370)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_907acd20c4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_907acd20c4(state, local_t2p_l315_124c45f2b1_0, local_t2p_l316_152145f1e3_1, local_t2p_l317_421895d534_2, local_t2p_l318_9016ab678c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_907acd20c4"
    if not _by_value:
        local_t2p_l318_9016ab678c_3 = local_t2p_l318_9016ab678c_3._value if not local_t2p_l318_9016ab678c_3._state else local_t2p_l318_9016ab678c_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_907acd20c4, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_907acd20c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_907acd20c4 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "extra", False, True)
        local_t2p_l319_55f9447d0a_5 = value_5
        value_7 = local_t2p_l319_55f9447d0a_5
        value_8 = local_t2p_l318_9016ab678c_3
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "additionalProperties", True)
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_9, True)
        value_11 = local_t2p_l319_55f9447d0a_5
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11, True)
        value_13 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_12, value_13, True)
        value_15 = value_14
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
        local_t2p_l320_011cf9de93_16 = _Cell(value_16)
        while True:
            value_18 = True
            if not value_18:
                break
            try:
                value_19 = local_t2p_l320_011cf9de93_16._value if not local_t2p_l320_011cf9de93_16._state else local_t2p_l320_011cf9de93_16.get()
                value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
                value_21 = not (value_20)
                if value_21:
                    value_22 = local_t2p_l319_55f9447d0a_5
                    value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
                    value_24 = False
                    value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
                    value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_23, value_25, True)
                    value_27 = value_26
                    value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_27,))
                    local_t2p_l320_011cf9de93_16._value = value_28
                    local_t2p_l320_011cf9de93_16._state = 0
                else:
                    raise _Break()
                value_29 = local_t2p_l320_011cf9de93_16._value if not local_t2p_l320_011cf9de93_16._state else local_t2p_l320_011cf9de93_16.get()
                value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_29, True)
                value_31 = not (value_30)
                if value_31:
                    value_32 = local_t2p_l319_55f9447d0a_5
                    value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32, True)
                    value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_33, True)
                    value_35 = value_34
                    value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                    value_37 = "object"
                    value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
                    value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_36, value_38, True)
                    value_40 = not (value_39)
                    value_41 = value_40
                    value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_41,))
                    local_t2p_l320_011cf9de93_16._value = value_42
                    local_t2p_l320_011cf9de93_16._state = 0
                else:
                    raise _Break()
                value_43 = local_t2p_l320_011cf9de93_16._value if not local_t2p_l320_011cf9de93_16._state else local_t2p_l320_011cf9de93_16.get()
                value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_43, True)
                value_45 = not (value_44)
                if value_45:
                    value_46 = local_t2p_l319_55f9447d0a_5
                    value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
                    value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_47, value_48, True)
                    value_50 = value_49
                    value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
                    local_t2p_l320_011cf9de93_16._value = value_51
                    local_t2p_l320_011cf9de93_16._state = 0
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
        value_52 = local_t2p_l320_011cf9de93_16._value if not local_t2p_l320_011cf9de93_16._state else local_t2p_l320_011cf9de93_16.get()
        value_53 = value_52
        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_53, True)
        if value_54:
            value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            return value_55
        else:
            pass
        value_56 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l321_fbd27d887b_56 = value_56
        value_58 = local_t2p_l321_fbd27d887b_56
        value_59 = "keys"
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
        value_61 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_58, value_60, True)
        local_t2p_l322_de35ee4485_61 = value_61
        value_63 = local_t2p_l321_fbd27d887b_56
        value_64 = local_t2p_l322_de35ee4485_61
        value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_63, value_64, True)
        local_t2p_l323_ed570822ba_65 = value_65
        value_67 = local_t2p_l323_ed570822ba_65
        value_68 = local_t2p_l321_fbd27d887b_56
        value_69 = local_t2p_l322_de35ee4485_61
        value_70 = local_t2p_l319_55f9447d0a_5
        value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70, True)
        value_72 = _Cell(value_71)
        value_73 = _Vector([value_72], 1)
        local_t2p_l324_b4cf9a5979_73 = _Cell(value_73)
        value_75 = local_t2p_l324_b4cf9a5979_73
        value_76 = value_75
        value_77 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_67, value_68, value_69, value_76, True)
        value_78 = value_77
        value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_78, "length", True)
        value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_79, True)
        if value_80:
            value_82 = local_t2p_l319_55f9447d0a_5
            value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82, True)
            value_81 = value_83
        else:
            value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_81 = value_84
        return value_81
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_85
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a8dc44878b = False
def fn____npm_cache_packages_e149b34141797f1bdf_a8dc44878b(state, local_t2p_l816_7a38bb7514_0, local_t2p_l817_3c945fe32a_1, local_t2p_l818_9c61db4393_2, local_t2p_l819_ac1b72ef0e_3, local_t2p_l820_155c17c366_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a8dc44878b"
    if not _by_value:
        local_t2p_l816_7a38bb7514_0 = local_t2p_l816_7a38bb7514_0._value if not local_t2p_l816_7a38bb7514_0._state else local_t2p_l816_7a38bb7514_0.get()
        local_t2p_l820_155c17c366_4 = local_t2p_l820_155c17c366_4._value if not local_t2p_l820_155c17c366_4._state else local_t2p_l820_155c17c366_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a8dc44878b, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a8dc44878b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a8dc44878b = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "seen", False, True)
        local_t2p_l821_1fd1a58e33_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ref", False, True)
        local_t2p_l822_2e65f76d5d_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "defId", False, True)
        local_t2p_l823_f61a35aebc_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "schema", False, True)
        local_t2p_l824_24222d541b_12 = value_12
        value_14 = local_t2p_l820_155c17c366_4
        value_15 = 1.0
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_15,))
        value_17 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_14, value_16, True)
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "schema", True)
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "$ref", True)
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
        if value_20:
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_21
        else:
            pass
        value_22 = local_t2p_l821_1fd1a58e33_6
        value_23 = local_t2p_l820_155c17c366_4
        value_24 = 1.0
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_24,))
        value_26 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_23, value_25, True)
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_26, True)
        value_28 = local_t2p_l816_7a38bb7514_0
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28, True)
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_31 = local_t2p_l820_155c17c366_4
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_32], 1)
        local_t2p_l825_ee2860b1a6_33 = _Cell(value_33)
        value_35 = local_t2p_l825_ee2860b1a6_33
        value_36 = value_35
        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_29, value_30, value_36, "makeURI", True, True)
        value_38 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_37, True)
        local_t2p_l826_eb84f48600_38 = value_38
        value_40 = local_t2p_l822_2e65f76d5d_8
        value_41 = local_t2p_l826_eb84f48600_38
        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_41, "ref", True)
        value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_42, True)
        value_44 = local_t2p_l823_f61a35aebc_10
        value_45 = local_t2p_l826_eb84f48600_38
        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_45, "defId", True)
        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_44, value_46, True)
        value_48 = local_t2p_l821_1fd1a58e33_6
        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48, True)
        local_t2p_l827_cb9fe9de61_49 = value_49
        value_51 = "def"
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        local_t2p_l828_23cbb029ff_52 = value_52
        value_54 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l829_99e41982d7_54 = value_54
        value_56 = local_t2p_l829_99e41982d7_54
        value_57 = local_t2p_l821_1fd1a58e33_6
        value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57, True)
        value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_58, "schema", True)
        value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_56, value_59, True)
        value_61 = local_t2p_l829_99e41982d7_54
        value_62 = value_61
        local_t2p_l830_503ec3ddf1_62 = value_62
        value_64 = local_t2p_l827_cb9fe9de61_49
        value_65 = local_t2p_l828_23cbb029ff_52
        value_66 = local_t2p_l830_503ec3ddf1_62
        value_67 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_64, value_65, value_66, True, True)
        value_68 = local_t2p_l830_503ec3ddf1_62
        value_69 = value_68
        value_70 = value_69
        value_71 = local_t2p_l823_f61a35aebc_10
        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71, True)
        value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_72, True)
        if value_73:
            value_74 = local_t2p_l821_1fd1a58e33_6
            value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_74, True)
            local_t2p_l831_ccd751c3fb_75 = value_75
            value_77 = "defId"
            value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
            local_t2p_l832_11000a4a39_78 = value_78
            value_80 = local_t2p_l823_f61a35aebc_10
            value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_80, True)
            local_t2p_l833_1647a4a6e9_81 = value_81
            value_83 = local_t2p_l831_ccd751c3fb_75
            value_84 = local_t2p_l832_11000a4a39_78
            value_85 = local_t2p_l833_1647a4a6e9_81
            value_86 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_83, value_84, value_85, True, True)
            value_87 = local_t2p_l833_1647a4a6e9_81
            value_88 = value_87
            value_89 = value_88
        else:
            pass
        value_90 = local_t2p_l824_24222d541b_12
        value_91 = local_t2p_l821_1fd1a58e33_6
        value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91, True)
        value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_92, "schema", True)
        value_94 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_90, value_93, True)
        value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
        local_t2p_l834_20f6b72b5c_95 = value_95
        value_97 = local_t2p_l824_24222d541b_12
        value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97, True)
        value_99 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, value_98, True)
        local_t2p_l835_11a38ffe53_99 = value_99
        while True:
            value_101 = local_t2p_l835_11a38ffe53_99
            value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, value_101, True)
            value_103 = value_102
            if not value_103:
                break
            try:
                value_104 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
                local_t2p_l836_70b0063153_104 = value_104
                value_106 = local_t2p_l836_70b0063153_104
                value_107 = local_t2p_l835_11a38ffe53_99
                value_108 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, value_107, True)
                value_109 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_106, value_108, True)
                value_110 = local_t2p_l824_24222d541b_12
                value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_110, True)
                value_112 = local_t2p_l836_70b0063153_104
                value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_112, True)
                value_114 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_111, value_113, True, True)
                value_115 = value_114
                value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_115,))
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
        value_117 = local_t2p_l824_24222d541b_12
        value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117, True)
        local_t2p_l837_b176fe1916_118 = value_118
        value_120 = "$ref"
        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
        local_t2p_l838_d87e7a1018_121 = value_121
        value_123 = local_t2p_l822_2e65f76d5d_8
        value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_123, True)
        local_t2p_l839_a396722b54_124 = value_124
        value_126 = local_t2p_l837_b176fe1916_118
        value_127 = local_t2p_l838_d87e7a1018_121
        value_128 = local_t2p_l839_a396722b54_124
        value_129 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_126, value_127, value_128, True, True)
        value_130 = local_t2p_l839_a396722b54_124
        value_131 = value_130
        value_132 = value_131
        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_133
        return None
    except _Return as returned:
        return returned.value
