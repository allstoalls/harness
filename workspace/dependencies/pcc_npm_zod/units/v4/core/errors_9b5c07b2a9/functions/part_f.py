# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_885c764578 = False
def fn____npm_cache_packages_e149b34141797f1bdf_885c764578(state, local_t2p_l42_cf6373f4d7_0, local_t2p_l43_afdf41e8b9_1, local_t2p_l44_98e87f3811_2, local_t2p_l45_43479e4ff3_3, local_t2p_l46_1d7e83e9bb_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_885c764578"
    if not _by_value:
        local_t2p_l45_43479e4ff3_3 = local_t2p_l45_43479e4ff3_3._value if not local_t2p_l45_43479e4ff3_3._state else local_t2p_l45_43479e4ff3_3.get()
        local_t2p_l46_1d7e83e9bb_4 = local_t2p_l46_1d7e83e9bb_4._value if not local_t2p_l46_1d7e83e9bb_4._state else local_t2p_l46_1d7e83e9bb_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_885c764578, unit_12834f974dd7, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_53c53f76f3c5, unit_704840b5a92e, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_885c764578:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_6 as unit_12834f974dd7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_c as unit_53c53f76f3c5
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_d as unit_704840b5a92e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_885c764578 = True
    try:
        value_6 = local_t2p_l46_1d7e83e9bb_4
        local_t2p_l47_e24738c294_6 = value_6
        value_8 = local_t2p_l47_e24738c294_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = _storage._equal_e18b50ad06c684(value_8, value_9)
        if value_10:
            def value_12():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_704840b5a92e.fn____npm_cache_packages_e149b34141797f1bdf_f5e57a501c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_12()
                return _Function(unit_704840b5a92e.fn____npm_cache_packages_e149b34141797f1bdf_f5e57a501c, invoke, clone, state._function_code(unit_704840b5a92e.fn____npm_cache_packages_e149b34141797f1bdf_f5e57a501c), (state, ))
            value_13 = value_12()
            value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(issue) => issue.message", False, True, value_13, True)
            value_11 = value_14
        else:
            value_15 = local_t2p_l47_e24738c294_6
            value_11 = value_15
        value_16 = value_11
        local_t2p_l48_6e13c3f6c3_16 = value_16
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fieldErrors", False, True)
        local_t2p_l49_dfa465f779_18 = value_18
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "formErrors", False, True)
        local_t2p_l50_a93244f920_20 = value_20
        value_22 = local_t2p_l49_dfa465f779_18
        value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l51_495981ac44_23 = value_23
        value_25 = local_t2p_l51_495981ac44_23
        value_26 = value_25
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_26, True)
        value_28 = local_t2p_l50_a93244f920_20
        value_29 = _Vector([], 0)
        local_t2p_l52_4223434bf1_29 = _Cell(value_29)
        value_31 = local_t2p_l52_4223434bf1_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_32, True)
        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_33, True)
        value_35 = local_t2p_l45_43479e4ff3_3
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "issues", True)
        value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_36, True)
        local_t2p_l53_5fc9cb59f5_37 = value_37
        value_39 = local_t2p_l53_5fc9cb59f5_37
        value_40 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_39, 0.0, True)
        local_t2p_l54_0591951947_40 = value_40
        value_42 = None
        try:
            try:
                while True:
                    value_44 = local_t2p_l54_0591951947_40
                    value_45 = value_44 >= 0.0
                    value_46 = value_45
                    if not value_46:
                        break
                    try:
                        def value_47():
                            nonlocal local_t2p_l45_43479e4ff3_3, local_t2p_l46_1d7e83e9bb_4, local_t2p_l54_0591951947_40
                            value_48 = local_t2p_l53_5fc9cb59f5_37
                            value_49 = local_t2p_l54_0591951947_40
                            value_50 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_48, value_49, True)
                            local_t2p_l55_88de113ff7_50 = value_50
                            value_52 = local_t2p_l55_88de113ff7_50
                            value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "path", True)
                            value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, "length", True)
                            value_55 = 0.0
                            value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_55,))
                            value_57 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_54, value_56, "Gt", True)
                            value_58 = value_57
                            value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_58,))
                            value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_59, True)
                            if value_60:
                                def value_61():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_12834f974dd7.fn____npm_cache_packages_e149b34141797f1bdf_72ee9abe24(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_61()
                                    return _Function(unit_12834f974dd7.fn____npm_cache_packages_e149b34141797f1bdf_72ee9abe24, invoke, clone, state._function_code(unit_12834f974dd7.fn____npm_cache_packages_e149b34141797f1bdf_72ee9abe24), (state, ))
                                value_62 = value_61()
                                value_63 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_errors_js:2859", "node", 3.0, "function node(obj, key, make) {\n    if (!Object.prototype.hasOwnProperty.call(obj, key)) {\n        if (key === \"__proto__\") {\n            Object.defineProperty(obj, key, { value: make(), writable: true, enumerable: true, configurable: true });\n        }\n        else {\n            obj[key] = make();\n        }\n    }\n    return obj[key];\n}", True, True, value_62, True)
                                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_65 = local_t2p_l49_dfa465f779_18
                                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65, True)
                                value_67 = _Cell(value_66)
                                value_68 = local_t2p_l55_88de113ff7_50
                                value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_68, "path", True)
                                value_70 = 0.0
                                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_70,))
                                value_72 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_69, value_71, True)
                                value_73 = _Cell(value_72)
                                def value_74():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_53c53f76f3c5.fn____npm_cache_packages_e149b34141797f1bdf_3f78ec3af9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_74()
                                    return _Function(unit_53c53f76f3c5.fn____npm_cache_packages_e149b34141797f1bdf_3f78ec3af9, invoke, clone, state._function_code(unit_53c53f76f3c5.fn____npm_cache_packages_e149b34141797f1bdf_3f78ec3af9), (state, ))
                                value_75 = value_74()
                                value_76 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "() => []", False, True, value_75, True)
                                value_77 = _Cell(value_76)
                                value_78 = _Vector([value_67, value_73, value_77], 3)
                                local_t2p_l56_3eec12e389_78 = _Cell(value_78)
                                value_80 = local_t2p_l56_3eec12e389_78
                                value_81 = value_80
                                value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_63, value_64, value_81, "node", True, True)
                                local_t2p_l57_b6d032597d_82 = value_82
                                value_84 = local_t2p_l57_b6d032597d_82
                                value_85 = "push"
                                value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                                value_87 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_84, value_86, True)
                                local_t2p_l58_6c79e4146d_87 = value_87
                                value_89 = local_t2p_l57_b6d032597d_82
                                value_90 = local_t2p_l58_6c79e4146d_87
                                value_91 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_89, value_90, True)
                                local_t2p_l59_1390630493_91 = value_91
                                value_93 = local_t2p_l59_1390630493_91
                                value_94 = local_t2p_l57_b6d032597d_82
                                value_95 = local_t2p_l58_6c79e4146d_87
                                value_96 = local_t2p_l48_6e13c3f6c3_16
                                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_98 = local_t2p_l55_88de113ff7_50
                                value_99 = _Cell(value_98)
                                value_100 = _Vector([value_99], 1)
                                local_t2p_l60_9f8a8b22eb_100 = _Cell(value_100)
                                value_102 = local_t2p_l60_9f8a8b22eb_100
                                value_103 = value_102
                                value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_96, value_97, value_103, "mapper", True, True)
                                value_105 = _Cell(value_104)
                                value_106 = _Vector([value_105], 1)
                                local_t2p_l61_2f58a2b6a6_106 = _Cell(value_106)
                                value_108 = local_t2p_l61_2f58a2b6a6_106
                                value_109 = value_108
                                value_110 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_93, value_94, value_95, value_109, True)
                                value_111 = value_110
                            else:
                                value_112 = local_t2p_l50_a93244f920_20
                                value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_112, True)
                                local_t2p_l62_b3013a9588_113 = value_113
                                value_115 = local_t2p_l62_b3013a9588_113
                                value_116 = "push"
                                value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_116,))
                                value_118 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_115, value_117, True)
                                local_t2p_l63_db453540ac_118 = value_118
                                value_120 = local_t2p_l62_b3013a9588_113
                                value_121 = local_t2p_l63_db453540ac_118
                                value_122 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_120, value_121, True)
                                local_t2p_l64_adcd6ff785_122 = value_122
                                value_124 = local_t2p_l64_adcd6ff785_122
                                value_125 = local_t2p_l62_b3013a9588_113
                                value_126 = local_t2p_l63_db453540ac_118
                                value_127 = local_t2p_l48_6e13c3f6c3_16
                                value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_129 = local_t2p_l55_88de113ff7_50
                                value_130 = _Cell(value_129)
                                value_131 = _Vector([value_130], 1)
                                local_t2p_l65_f9c133897b_131 = _Cell(value_131)
                                value_133 = local_t2p_l65_f9c133897b_131
                                value_134 = value_133
                                value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_127, value_128, value_134, "mapper", True, True)
                                value_136 = _Cell(value_135)
                                value_137 = _Vector([value_136], 1)
                                local_t2p_l66_5e235f308e_137 = _Cell(value_137)
                                value_139 = local_t2p_l66_5e235f308e_137
                                value_140 = value_139
                                value_141 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_124, value_125, value_126, value_140, True)
                                value_142 = value_141
                        value_47()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_143():
                            nonlocal local_t2p_l45_43479e4ff3_3, local_t2p_l46_1d7e83e9bb_4, local_t2p_l54_0591951947_40
                            value_144 = local_t2p_l53_5fc9cb59f5_37
                            value_145 = local_t2p_l54_0591951947_40
                            value_146 = value_145 + 1.0
                            value_147 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_144, value_146, True)
                            local_t2p_l54_0591951947_40 = value_147
                        value_143()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_43:
                if value_43.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l67_c324e1f797_147 = _Cell(value_43.value)
                    value_149 = None
                    try:
                        try:
                            def value_151():
                                nonlocal local_t2p_l45_43479e4ff3_3, local_t2p_l46_1d7e83e9bb_4, local_t2p_l54_0591951947_40
                                value_152 = local_t2p_l53_5fc9cb59f5_37
                                value_153 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_152, True)
                            value_151()
                        except _Thrown as value_150:
                            if value_150.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l68_7c1e8a52bd_153 = _Cell(value_150.value)
                            else:
                                raise
                    except BaseException as value_150:
                        value_149 = value_150
                    if not isinstance(value_149, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_149):
                                pass
                        except BaseException as value_150:
                            value_149 = value_150
                    if value_149 is not None:
                        raise value_149
                    value_155 = local_t2p_l67_c324e1f797_147._value if not local_t2p_l67_c324e1f797_147._state else local_t2p_l67_c324e1f797_147.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_155, True)
                else:
                    raise
        except BaseException as value_43:
            value_42 = value_43
        if not isinstance(value_42, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_42):
                    value_156 = local_t2p_l53_5fc9cb59f5_37
                    value_157 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_156, True)
            except BaseException as value_43:
                value_42 = value_43
        if value_42 is not None:
            raise value_42
        value_158 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l69_b7c6e616fa_158 = value_158
        value_160 = local_t2p_l69_b7c6e616fa_158
        value_161 = local_t2p_l50_a93244f920_20
        value_162 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_161, True)
        value_163 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_160, "formErrors", value_162, True)
        value_164 = local_t2p_l69_b7c6e616fa_158
        value_165 = local_t2p_l49_dfa465f779_18
        value_166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_165, True)
        value_167 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_164, "fieldErrors", value_166, True)
        value_168 = local_t2p_l69_b7c6e616fa_158
        value_169 = value_168
        raise _Return(value_169)
        value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_170)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ff3010f9b8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ff3010f9b8(state, local_t2p_l148_6d4368a803_0, local_t2p_l149_a3697c3e83_1, local_t2p_l150_e87f8ce08f_2, local_t2p_l151_9fc4f6207a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ff3010f9b8"
    if not _by_value:
        local_t2p_l151_9fc4f6207a_3 = local_t2p_l151_9fc4f6207a_3._value if not local_t2p_l151_9fc4f6207a_3._state else local_t2p_l151_9fc4f6207a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ff3010f9b8, unit_3ba0cc875d5f, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ff3010f9b8:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_e as unit_3ba0cc875d5f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ff3010f9b8 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "lines", False, True)
        local_t2p_l152_3241db987f_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "issues", False, True)
        local_t2p_l153_32630c5be0_7 = value_7
        value_9 = local_t2p_l152_3241db987f_5
        value_10 = _Vector([], 0)
        local_t2p_l154_d6377fcd0c_10 = _Cell(value_10)
        value_12 = local_t2p_l154_d6377fcd0c_10
        value_13 = value_12
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_13, True)
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_14, True)
        value_16 = local_t2p_l153_32630c5be0_7
        value_17 = _Vector([], 0)
        local_t2p_l155_a896252f35_17 = _Cell(value_17)
        value_19 = local_t2p_l155_a896252f35_17
        value_20 = local_t2p_l151_9fc4f6207a_3
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "issues", True)
        value_22 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_19, value_21, True)
        value_23 = local_t2p_l155_a896252f35_17
        value_24 = value_23
        value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_24, True)
        local_t2p_l156_cfe87aebb9_25 = value_25
        value_27 = local_t2p_l156_cfe87aebb9_25
        value_28 = "sort"
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
        value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_27, value_29, True)
        local_t2p_l157_50fb04dc1b_30 = value_30
        value_32 = local_t2p_l156_cfe87aebb9_25
        value_33 = local_t2p_l157_50fb04dc1b_30
        value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_32, value_33, True)
        local_t2p_l158_d72a5b5a82_34 = value_34
        value_36 = local_t2p_l158_d72a5b5a82_34
        value_37 = local_t2p_l156_cfe87aebb9_25
        value_38 = local_t2p_l157_50fb04dc1b_30
        def value_39():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_36ee857dc9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_39()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_36ee857dc9, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_36ee857dc9), (state, ))
        value_40 = value_39()
        value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(a, b) => (a.path ?? []).length - (b.path ?? []).length", False, True, value_40, True)
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l159_6525af1b89_43 = _Cell(value_43)
        value_45 = local_t2p_l159_6525af1b89_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_36, value_37, value_38, value_46, True)
        value_48 = value_47
        value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_48, True)
        value_50 = local_t2p_l153_32630c5be0_7
        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50, True)
        value_52 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_51, True)
        local_t2p_l160_dba3228c45_52 = value_52
        value_54 = local_t2p_l160_dba3228c45_52
        value_55 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_54, 0.0, True)
        local_t2p_l161_56399994a4_55 = value_55
        value_57 = None
        try:
            try:
                while True:
                    value_59 = local_t2p_l161_56399994a4_55
                    value_60 = value_59 >= 0.0
                    value_61 = value_60
                    if not value_61:
                        break
                    try:
                        def value_62():
                            nonlocal local_t2p_l151_9fc4f6207a_3, local_t2p_l161_56399994a4_55
                            value_63 = local_t2p_l160_dba3228c45_52
                            value_64 = local_t2p_l161_56399994a4_55
                            value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_63, value_64, True)
                            local_t2p_l162_8080691cd2_65 = value_65
                            value_67 = local_t2p_l152_3241db987f_5
                            value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67, True)
                            local_t2p_l163_2b47db7f96_68 = value_68
                            value_70 = local_t2p_l163_2b47db7f96_68
                            value_71 = "push"
                            value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
                            value_73 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_70, value_72, True)
                            local_t2p_l164_eedf7b2887_73 = value_73
                            value_75 = local_t2p_l163_2b47db7f96_68
                            value_76 = local_t2p_l164_eedf7b2887_73
                            value_77 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_75, value_76, True)
                            local_t2p_l165_e9f40e69ab_77 = value_77
                            value_79 = local_t2p_l165_e9f40e69ab_77
                            value_80 = local_t2p_l163_2b47db7f96_68
                            value_81 = local_t2p_l164_eedf7b2887_73
                            value_82 = "✖ "
                            value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
                            value_84 = local_t2p_l162_8080691cd2_65
                            value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_84, "message", True)
                            value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_85, True)
                            value_87 = ""
                            value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                            value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_86, value_88, True)
                            value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_83, value_89, True)
                            value_91 = _Cell(value_90)
                            value_92 = _Vector([value_91], 1)
                            local_t2p_l166_17780fbaaa_92 = _Cell(value_92)
                            value_94 = local_t2p_l166_17780fbaaa_92
                            value_95 = value_94
                            value_96 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_79, value_80, value_81, value_95, True)
                            value_97 = value_96
                            value_98 = local_t2p_l162_8080691cd2_65
                            value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_98, "path", True)
                            local_t2p_l167_539316a31d_99 = value_99
                            value_101 = local_t2p_l167_539316a31d_99
                            value_102 = value_101.tag
                            value_103 = value_102 == 0
                            value_104 = value_103
                            if not value_103:
                                value_105 = local_t2p_l167_539316a31d_99
                                value_106 = value_105.tag
                                value_107 = value_106 == 1
                                value_104 = value_107
                            if value_104:
                                value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_108 = value_109
                            else:
                                value_110 = local_t2p_l167_539316a31d_99
                                value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_110, "length", True)
                                value_108 = value_111
                            value_112 = value_108
                            value_113 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_112, True)
                            if value_113:
                                value_114 = local_t2p_l152_3241db987f_5
                                value_115 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_114, True)
                                local_t2p_l168_b0cb593167_115 = value_115
                                value_117 = local_t2p_l168_b0cb593167_115
                                value_118 = "push"
                                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
                                value_120 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_117, value_119, True)
                                local_t2p_l169_cfb1510321_120 = value_120
                                value_122 = local_t2p_l168_b0cb593167_115
                                value_123 = local_t2p_l169_cfb1510321_120
                                value_124 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_122, value_123, True)
                                local_t2p_l170_ee05324780_124 = value_124
                                value_126 = local_t2p_l170_ee05324780_124
                                value_127 = local_t2p_l168_b0cb593167_115
                                value_128 = local_t2p_l169_cfb1510321_120
                                value_129 = "  → at "
                                value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
                                def value_131():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_3ba0cc875d5f.fn____npm_cache_packages_e149b34141797f1bdf_bb1fcfe739(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_131()
                                    return _Function(unit_3ba0cc875d5f.fn____npm_cache_packages_e149b34141797f1bdf_bb1fcfe739, invoke, clone, state._function_code(unit_3ba0cc875d5f.fn____npm_cache_packages_e149b34141797f1bdf_bb1fcfe739), (state, ))
                                value_132 = value_131()
                                value_133 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_errors_js:9851", "toDotPath", 1.0, "function toDotPath(_path) {\n    const segs = [];\n    const path = _path.map((seg) => (typeof seg === \"object\" ? seg.key : seg));\n    for (const seg of path) {\n        if (typeof seg === \"number\")\n            segs.push(`[${seg}]`);\n        else if (typeof seg === \"symbol\")\n            segs.push(`[${JSON.stringify(String(seg))}]`);\n        else if (/[^\\w$]/.test(seg))\n            segs.push(`[${JSON.stringify(seg)}]`);\n        else {\n            if (segs.length)\n                segs.push(\".\");\n            segs.push(seg);\n        }\n    }\n    return segs.join(\"\");\n}", True, True, value_132, True)
                                value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_135 = local_t2p_l162_8080691cd2_65
                                value_136 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_135, "path", True)
                                value_137 = _Cell(value_136)
                                value_138 = _Vector([value_137], 1)
                                local_t2p_l171_a234491217_138 = _Cell(value_138)
                                value_140 = local_t2p_l171_a234491217_138
                                value_141 = value_140
                                value_142 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_133, value_134, value_141, "toDotPath", True, True)
                                value_143 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_142, True)
                                value_144 = ""
                                value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_144,))
                                value_146 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_143, value_145, True)
                                value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_130, value_146, True)
                                value_148 = _Cell(value_147)
                                value_149 = _Vector([value_148], 1)
                                local_t2p_l172_329f1406cf_149 = _Cell(value_149)
                                value_151 = local_t2p_l172_329f1406cf_149
                                value_152 = value_151
                                value_153 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_126, value_127, value_128, value_152, True)
                                value_154 = value_153
                            else:
                                pass
                        value_62()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_155():
                            nonlocal local_t2p_l151_9fc4f6207a_3, local_t2p_l161_56399994a4_55
                            value_156 = local_t2p_l160_dba3228c45_52
                            value_157 = local_t2p_l161_56399994a4_55
                            value_158 = value_157 + 1.0
                            value_159 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_156, value_158, True)
                            local_t2p_l161_56399994a4_55 = value_159
                        value_155()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_58:
                if value_58.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l173_06567c6827_159 = _Cell(value_58.value)
                    value_161 = None
                    try:
                        try:
                            def value_163():
                                nonlocal local_t2p_l151_9fc4f6207a_3, local_t2p_l161_56399994a4_55
                                value_164 = local_t2p_l160_dba3228c45_52
                                value_165 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_164, True)
                            value_163()
                        except _Thrown as value_162:
                            if value_162.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l174_40543aba3e_165 = _Cell(value_162.value)
                            else:
                                raise
                    except BaseException as value_162:
                        value_161 = value_162
                    if not isinstance(value_161, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_161):
                                pass
                        except BaseException as value_162:
                            value_161 = value_162
                    if value_161 is not None:
                        raise value_161
                    value_167 = local_t2p_l173_06567c6827_159._value if not local_t2p_l173_06567c6827_159._state else local_t2p_l173_06567c6827_159.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_167, True)
                else:
                    raise
        except BaseException as value_58:
            value_57 = value_58
        if not isinstance(value_57, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_57):
                    value_168 = local_t2p_l160_dba3228c45_52
                    value_169 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_168, True)
            except BaseException as value_58:
                value_57 = value_58
        if value_57 is not None:
            raise value_57
        value_170 = local_t2p_l152_3241db987f_5
        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_170, True)
        local_t2p_l175_9a4619eb6b_171 = value_171
        value_173 = local_t2p_l175_9a4619eb6b_171
        value_174 = "join"
        value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
        value_176 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_173, value_175, True)
        local_t2p_l176_e12fe5541c_176 = value_176
        value_178 = local_t2p_l175_9a4619eb6b_171
        value_179 = local_t2p_l176_e12fe5541c_176
        value_180 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_178, value_179, True)
        local_t2p_l177_6943ff4e80_180 = value_180
        value_182 = local_t2p_l177_6943ff4e80_180
        value_183 = local_t2p_l175_9a4619eb6b_171
        value_184 = local_t2p_l176_e12fe5541c_176
        value_185 = "\n"
        value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_185,))
        value_187 = _Cell(value_186)
        value_188 = _Vector([value_187], 1)
        local_t2p_l178_3fae759af4_188 = _Cell(value_188)
        value_190 = local_t2p_l178_3fae759af4_188
        value_191 = value_190
        value_192 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_182, value_183, value_184, value_191, True)
        value_193 = value_192
        raise _Return(value_193)
        value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_194)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_247c208d9d = False
def fn____npm_cache_packages_e149b34141797f1bdf_247c208d9d(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_247c208d9d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_247c208d9d, unit_05c5b9600a1d, unit_232313f05355, unit_3ba0cc875d5f, unit_51fda80c043a, unit_58e64ad79ed1, unit_5f1acd6a945c, unit_6748c8aed5c7, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_247c208d9d:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_e as unit_3ba0cc875d5f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_5 as unit_58e64ad79ed1
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import errors_9b5c07b2a9 as unit_6748c8aed5c7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_247c208d9d = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_dcae06f633
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l179_3f91bb9e57_2 = value_2
        value_4 = local_t2p_l179_3f91bb9e57_2
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_58e64ad79ed1.fn____npm_cache_packages_e149b34141797f1bdf_21e0ea8772(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(unit_58e64ad79ed1.fn____npm_cache_packages_e149b34141797f1bdf_21e0ea8772, invoke, clone, state._function_code(unit_58e64ad79ed1.fn____npm_cache_packages_e149b34141797f1bdf_21e0ea8772), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_errors_js:462", "_getMessage", 0.0, "function _getMessage() {\n    const internals = this._zod;\n    internals.message ?? (internals.message = JSON.stringify(internals.def, util.jsonStringifyReplacer, 2));\n    return internals.message;\n}", True, True, value_6, True)
        value_8 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_4, "get", value_7, True)
        value_9 = local_t2p_l179_3f91bb9e57_2
        def value_10():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_58e64ad79ed1.fn____npm_cache_packages_e149b34141797f1bdf_f33ba047d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_10()
            return _Function(unit_58e64ad79ed1.fn____npm_cache_packages_e149b34141797f1bdf_f33ba047d1, invoke, clone, state._function_code(unit_58e64ad79ed1.fn____npm_cache_packages_e149b34141797f1bdf_f33ba047d1), (state, ))
        value_11 = value_10()
        value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_errors_js:661", "_setMessage", 1.0, "function _setMessage(value) {\n    this._zod.message = value;\n}", True, True, value_11, True)
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "set", value_12, True)
        value_14 = local_t2p_l179_3f91bb9e57_2
        value_15 = True
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_14, "enumerable", value_16, True)
        value_18 = local_t2p_l179_3f91bb9e57_2
        value_19 = True
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_18, "configurable", value_20, True)
        value_22 = local_t2p_l179_3f91bb9e57_2
        value_23 = value_22
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_23, True)
        value_25 = state.global____npm_cache_packages_e149b34141797f1bdf_bc24dadaff
        value_25 = value_25._value if not value_25._state else value_25.get()
        value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l180_1b5db7117d_26 = value_26
        value_28 = local_t2p_l180_1b5db7117d_26
        value_29 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_28, "value", value_29, True)
        value_31 = local_t2p_l180_1b5db7117d_26
        value_32 = False
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
        value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_31, "enumerable", value_33, True)
        value_35 = local_t2p_l180_1b5db7117d_26
        value_36 = value_35
        value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_25, value_36, True)
        value_38 = state.global____npm_cache_packages_e149b34141797f1bdf_689203b24d
        value_38 = value_38._value if not value_38._state else value_38.get()
        value_39 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "WeakSet", True, True)
        value_40 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_40, "prototype", True)
        value_42 = _Cell(value_41)
        value_43 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_43, "prototype", True)
        value_45 = _Cell(value_44)
        value_46 = _Vector([value_42, value_45], 2)
        local_t2p_l181_d33c509333_46 = _Cell(value_46)
        value_48 = local_t2p_l181_d33c509333_46
        value_49 = value_48
        value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_49, True)
        value_51 = _Cell(value_50)
        value_52 = _Vector([value_51], 1)
        local_t2p_l182_cadb927072_52 = _Cell(value_52)
        value_54 = local_t2p_l182_cadb927072_52
        value_55 = value_54
        value_56 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_39, value_55, True)
        value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_38, value_56, True)
        value_58 = state.global____npm_cache_packages_e149b34141797f1bdf_be857208c2
        value_58 = value_58._value if not value_58._state else value_58.get()
        def value_59():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_3ba0cc875d5f.fn____npm_cache_packages_e149b34141797f1bdf_e4f6a4c0c1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_59()
            return _Function(unit_3ba0cc875d5f.fn____npm_cache_packages_e149b34141797f1bdf_e4f6a4c0c1, invoke, clone, state._function_code(unit_3ba0cc875d5f.fn____npm_cache_packages_e149b34141797f1bdf_e4f6a4c0c1), (state, ))
        value_60 = value_59()
        value_61 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "initializer", 2.0, "(inst, def) => {\n    inst.name = \"$ZodError\";\n    // `_zod` is already non-enumerable: $constructor's init defined it with this same descriptor\n    _issuesDesc.value = def;\n    Object.defineProperty(inst, \"issues\", _issuesDesc);\n    // Clear the shared slot; a retained `value` pins the last error's issues.\n    _issuesDesc.value = undefined;\n    Object.defineProperty(inst, \"message\", _messageDesc);\n    /* `toString` lives as a non-enumerable lazy getter on the shared\n     * prototype; on first access it caches a per-instance closure so\n     * detached usage still works. */\n    const proto = Object.getPrototypeOf(inst);\n    if (!_installedToString.has(proto)) {\n        _installedToString.add(proto);\n        Object.defineProperty(proto, \"toString\", {\n            configurable: true,\n            enumerable: false,\n            get() {\n                const value = () => this.message;\n                Object.defineProperty(this, \"toString\", { value, configurable: true, writable: true });\n                return value;\n            },\n            set(value) {\n                Object.defineProperty(this, \"toString\", { value, configurable: true, writable: true });\n            },\n        });\n    }\n}", False, True, value_60, True)
        value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_58, value_61, True)
        value_63 = state.global____npm_cache_packages_e149b34141797f1bdf_6d1b329ded
        value_63 = value_63._value if not value_63._state else value_63.get()
        value_64 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_64 = value_64._value if not value_64._state else value_64.get()
        value_65 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_64, "$constructor", "$constructor", True)
        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_67 = "$ZodError"
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
        value_69 = _Cell(value_68)
        value_70 = state.global____npm_cache_packages_e149b34141797f1bdf_be857208c2
        value_70 = value_70._value if not value_70._state else value_70.get()
        value_71 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_70, "initializer", True)
        value_72 = _Cell(value_71)
        value_73 = _Vector([value_69, value_72], 2)
        local_t2p_l183_c8ce4b4dfb_73 = _Cell(value_73)
        value_75 = local_t2p_l183_c8ce4b4dfb_73
        value_76 = value_75
        value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_65, value_66, value_76, "$constructor", True, True)
        value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_63, value_77, True)
        value_79 = state.global____npm_cache_packages_e149b34141797f1bdf_ba3dfad863
        value_79 = value_79._value if not value_79._state else value_79.get()
        value_80 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_80 = value_80._value if not value_80._state else value_80.get()
        value_81 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_80, "$constructor", "$constructor", True)
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_83 = "$ZodError"
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
        value_85 = _Cell(value_84)
        value_86 = state.global____npm_cache_packages_e149b34141797f1bdf_be857208c2
        value_86 = value_86._value if not value_86._state else value_86.get()
        value_87 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_86, "initializer", True)
        value_88 = _Cell(value_87)
        value_89 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_90 = _Cell(value_89)
        value_91 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l184_b59a86a168_91 = value_91
        value_93 = local_t2p_l184_b59a86a168_91
        value_94 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        value_95 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_93, "Parent", value_94, True)
        value_96 = local_t2p_l184_b59a86a168_91
        value_97 = value_96
        value_98 = _Cell(value_97)
        value_99 = _Vector([value_85, value_88, value_90, value_98], 4)
        local_t2p_l185_cf50a3ed13_99 = _Cell(value_99)
        value_101 = local_t2p_l185_cf50a3ed13_99
        value_102 = value_101
        value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_81, value_82, value_102, "$constructor", True, True)
        value_104 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_79, value_103, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3b9766f671 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3b9766f671(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3b9766f671"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b9766f671, unit_05c5b9600a1d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b9766f671:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b9766f671 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3c4bfcba08 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3c4bfcba08(state, local_t2p_l404_5f22ac6c13_0, local_t2p_l405_1e5446f27f_1, local_t2p_l406_d8306e591d_2, local_t2p_l407_abe4c55afc_3, local_t2p_l408_0278637f05_4, local_t2p_l409_9f61996219_5, local_t2p_l410_988862de5b_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3c4bfcba08"
    if not _by_value:
        local_t2p_l404_5f22ac6c13_0 = local_t2p_l404_5f22ac6c13_0._value if not local_t2p_l404_5f22ac6c13_0._state else local_t2p_l404_5f22ac6c13_0.get()
        local_t2p_l405_1e5446f27f_1 = local_t2p_l405_1e5446f27f_1._value if not local_t2p_l405_1e5446f27f_1._state else local_t2p_l405_1e5446f27f_1.get()
        local_t2p_l406_d8306e591d_2 = local_t2p_l406_d8306e591d_2._value if not local_t2p_l406_d8306e591d_2._state else local_t2p_l406_d8306e591d_2.get()
        local_t2p_l410_988862de5b_6 = local_t2p_l410_988862de5b_6._value if not local_t2p_l410_988862de5b_6._state else local_t2p_l410_988862de5b_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3c4bfcba08, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3c4bfcba08:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3c4bfcba08 = True
    try:
        value_8 = local_t2p_l404_5f22ac6c13_0
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l411_d1da75cbbd_11 = value_11
        value_13 = local_t2p_l411_d1da75cbbd_11
        value_14 = local_t2p_l410_988862de5b_6
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "issues", value_14, True)
        value_16 = local_t2p_l411_d1da75cbbd_11
        value_17 = value_16
        value_18 = _Cell(value_17)
        value_19 = _Vector([], 0)
        local_t2p_l412_d6f2a82f83_19 = _Cell(value_19)
        value_21 = local_t2p_l412_d6f2a82f83_19
        value_22 = local_t2p_l405_1e5446f27f_1
        value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_21, value_22, True)
        value_24 = local_t2p_l412_d6f2a82f83_19
        value_25 = local_t2p_l406_d8306e591d_2
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "path", True)
        value_27 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_24, value_26, True)
        value_28 = local_t2p_l412_d6f2a82f83_19
        value_29 = value_28
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_29, True)
        value_31 = _Cell(value_30)
        value_32 = _Vector([value_18, value_31], 2)
        local_t2p_l413_db0194291d_32 = _Cell(value_32)
        value_34 = local_t2p_l413_db0194291d_32
        value_35 = value_34
        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_35, "processError", True, True)
        return value_36
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_36ee857dc9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_36ee857dc9(state, local_t2p_l522_60f1e343f3_0, local_t2p_l523_dc52ff6926_1, local_t2p_l524_fe15ee999e_2, local_t2p_l525_a3d70e171d_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_36ee857dc9"
    if not _by_value:
        local_t2p_l522_60f1e343f3_0 = local_t2p_l522_60f1e343f3_0._value if not local_t2p_l522_60f1e343f3_0._state else local_t2p_l522_60f1e343f3_0.get()
        local_t2p_l523_dc52ff6926_1 = local_t2p_l523_dc52ff6926_1._value if not local_t2p_l523_dc52ff6926_1._state else local_t2p_l523_dc52ff6926_1.get()
        local_t2p_l525_a3d70e171d_3 = local_t2p_l525_a3d70e171d_3._value if not local_t2p_l525_a3d70e171d_3._state else local_t2p_l525_a3d70e171d_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_36ee857dc9, unit_4bfbd134225b, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_36ee857dc9:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_9 as unit_4bfbd134225b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_36ee857dc9 = True
    try:
        value_5 = local_t2p_l525_a3d70e171d_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l522_60f1e343f3_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l523_dc52ff6926_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l525_a3d70e171d_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l525_a3d70e171d_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_4bfbd134225b.fn____npm_cache_packages_e149b34141797f1bdf_1c2decb952(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1e55c0b538 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1e55c0b538(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1e55c0b538"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1e55c0b538, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1e55c0b538:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1e55c0b538 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodRealError", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
