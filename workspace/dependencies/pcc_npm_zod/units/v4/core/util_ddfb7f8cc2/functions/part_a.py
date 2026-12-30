# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_3b2bb47112 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3b2bb47112(state, local_t2p_l204_5d2babe075_0, local_t2p_l205_1523613f66_1, local_t2p_l206_5d7f623191_2, local_t2p_l207_f203ca8f52_3, local_t2p_l208_22c452a454_4, local_t2p_l209_724b6680cc_5, local_t2p_l210_0f00f135c2_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3b2bb47112"
    if not _by_value:
        local_t2p_l207_f203ca8f52_3 = local_t2p_l207_f203ca8f52_3._value if not local_t2p_l207_f203ca8f52_3._state else local_t2p_l207_f203ca8f52_3.get()
        local_t2p_l208_22c452a454_4 = local_t2p_l208_22c452a454_4._value if not local_t2p_l208_22c452a454_4._state else local_t2p_l208_22c452a454_4.get()
        local_t2p_l209_724b6680cc_5 = local_t2p_l209_724b6680cc_5._value if not local_t2p_l209_724b6680cc_5._state else local_t2p_l209_724b6680cc_5.get()
        local_t2p_l210_0f00f135c2_6 = local_t2p_l210_0f00f135c2_6._value if not local_t2p_l210_0f00f135c2_6._state else local_t2p_l210_0f00f135c2_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b2bb47112, unit_377699ecef4b, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8fb20d2375d2, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_a4969f2b5aad, unit_a6ebd21cccb4, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b2bb47112:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b2bb47112 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "raw", False, True)
        local_t2p_l211_804722c2e7_8 = value_8
        value_10 = local_t2p_l211_804722c2e7_8
        def value_11():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_11()
            return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fc885e1295), (state, ))
        value_12 = value_11()
        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:4232", "sourceShape", 1.0, "function sourceShape(schema) {\n    return rawShape(schema._zod.def) ?? schema._zod.def.shape;\n}", True, True, value_12, True)
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_15 = local_t2p_l208_22c452a454_4
        value_16 = _Cell(value_15)
        value_17 = _Vector([value_16], 1)
        local_t2p_l212_c44a312e45_17 = _Cell(value_17)
        value_19 = local_t2p_l212_c44a312e45_17
        value_20 = value_19
        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_13, value_14, value_20, "sourceShape", True, True)
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_21, True)
        value_23 = local_t2p_l209_724b6680cc_5
        value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_23, True)
        local_t2p_l213_82c75efeee_24 = value_24
        value_26 = local_t2p_l213_82c75efeee_24
        value_27 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_26, 0.0, True)
        local_t2p_l214_0cab2ba1c0_27 = value_27
        value_29 = None
        try:
            try:
                while True:
                    value_31 = local_t2p_l214_0cab2ba1c0_27
                    value_32 = value_31 >= 0.0
                    value_33 = value_32
                    if not value_33:
                        break
                    try:
                        def value_34():
                            nonlocal local_t2p_l207_f203ca8f52_3, local_t2p_l208_22c452a454_4, local_t2p_l209_724b6680cc_5, local_t2p_l210_0f00f135c2_6, local_t2p_l214_0cab2ba1c0_27
                            value_35 = local_t2p_l213_82c75efeee_24
                            value_36 = local_t2p_l214_0cab2ba1c0_27
                            value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_35, value_36, True)
                            local_t2p_l215_d22d0faa12_37 = value_37
                            value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "desc", False, True)
                            local_t2p_l216_8c17a7d239_39 = value_39
                            value_41 = local_t2p_l216_8c17a7d239_39
                            value_42 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                            local_t2p_l217_b4ca42f6f8_42 = value_42
                            value_44 = local_t2p_l217_b4ca42f6f8_42
                            value_45 = "getOwnPropertyDescriptor"
                            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                            value_47 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_44, value_46, True)
                            local_t2p_l218_d0778f7314_47 = value_47
                            value_49 = local_t2p_l217_b4ca42f6f8_42
                            value_50 = local_t2p_l218_d0778f7314_47
                            value_51 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_49, value_50, True)
                            local_t2p_l219_02df5149c4_51 = value_51
                            value_53 = local_t2p_l219_02df5149c4_51
                            value_54 = local_t2p_l217_b4ca42f6f8_42
                            value_55 = local_t2p_l218_d0778f7314_47
                            value_56 = local_t2p_l211_804722c2e7_8
                            value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
                            value_58 = _Cell(value_57)
                            value_59 = local_t2p_l215_d22d0faa12_37
                            value_60 = _Cell(value_59)
                            value_61 = _Vector([value_58, value_60], 2)
                            local_t2p_l220_e44eb8cb0e_61 = _Cell(value_61)
                            value_63 = local_t2p_l220_e44eb8cb0e_61
                            value_64 = value_63
                            value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_53, value_54, value_55, value_64, True)
                            value_66 = value_65
                            value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_41, value_66, True)
                            value_68 = local_t2p_l216_8c17a7d239_39
                            value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68, True)
                            value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_69, "enumerable", True)
                            value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_70, True)
                            value_72 = not (value_71)
                            value_73 = value_72
                            value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_73,))
                            value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_74, True)
                            if value_75:
                                raise _Continue()
                            else:
                                pass
                            value_76 = local_t2p_l216_8c17a7d239_39
                            value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76, True)
                            value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, "get", True)
                            value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_78, True)
                            if value_79:
                                def value_80():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_11f50ee403(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_80()
                                    return _Function(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_11f50ee403, invoke, clone, state._function_code(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_11f50ee403), (state, ))
                                value_81 = value_80()
                                value_82 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:4430", "deferProp", 3.0, "function deferProp(target, key, getter) {\n    Object.defineProperty(target, key, {\n        get() {\n            const value = getter();\n            assignProp(this, key, value);\n            return value;\n        },\n        enumerable: true,\n        configurable: true,\n    });\n}", True, True, value_81, True)
                                value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_84 = local_t2p_l207_f203ca8f52_3
                                value_85 = _Cell(value_84)
                                value_86 = local_t2p_l215_d22d0faa12_37
                                value_87 = _Cell(value_86)
                                value_88 = local_t2p_l208_22c452a454_4
                                value_89 = _Cell(value_88)
                                value_90 = local_t2p_l210_0f00f135c2_6
                                value_91 = _Cell(value_90)
                                value_92 = local_t2p_l215_d22d0faa12_37
                                value_93 = _Cell(value_92)
                                def value_94(capture0, capture1, capture2):
                                    def invoke(argument3, argument4, argument5, argument6):
                                        return unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_f7e815e187(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                    def clone():
                                        value_95 = capture0._value if not capture0._state else capture0.get()
                                        value_96 = _storage._copy_e18b50ad06c684(value_95, True)
                                        value_97 = _Cell(value_96)
                                        value_98 = capture1._value if not capture1._state else capture1.get()
                                        value_99 = _storage._copy_e18b50ad06c684(value_98, True)
                                        value_100 = _Cell(value_99)
                                        value_101 = capture2._value if not capture2._state else capture2.get()
                                        value_102 = _storage._copy_e18b50ad06c684(value_101, True)
                                        value_103 = _Cell(value_102)
                                        return value_94(value_97, value_100, value_103)
                                    return _Function(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_f7e815e187, invoke, clone, state._function_code(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_f7e815e187), (state, capture0, capture1, capture2,))
                                value_104 = value_94(value_89, value_91, value_93)
                                value_105 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "() => {\n                const value = source._zod.def.shape[key];\n                return wrap ? wrap(value, key) : value;\n            }", False, True, value_104, True)
                                value_106 = _Cell(value_105)
                                value_107 = _Vector([value_85, value_87, value_106], 3)
                                local_t2p_l221_d6c300ab65_107 = _Cell(value_107)
                                value_109 = local_t2p_l221_d6c300ab65_107
                                value_110 = value_109
                                value_111 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_82, value_83, value_110, "deferProp", True, True)
                            else:
                                def value_112():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_ca856125f8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_112()
                                    return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_ca856125f8, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_ca856125f8), (state, ))
                                value_113 = value_112()
                                value_114 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:5021", "putProp", 3.0, "function putProp(target, key, value) {\n    if (key in target)\n        assignProp(target, key, value);\n    else\n        target[key] = value;\n}", True, True, value_113, True)
                                value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_116 = local_t2p_l207_f203ca8f52_3
                                value_117 = _Cell(value_116)
                                value_118 = local_t2p_l215_d22d0faa12_37
                                value_119 = _Cell(value_118)
                                value_120 = local_t2p_l210_0f00f135c2_6
                                value_121 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_120, True)
                                if value_121:
                                    value_123 = local_t2p_l210_0f00f135c2_6
                                    value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_125 = local_t2p_l216_8c17a7d239_39
                                    value_126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_125, True)
                                    value_127 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_126, "value", True)
                                    value_128 = _Cell(value_127)
                                    value_129 = local_t2p_l215_d22d0faa12_37
                                    value_130 = _Cell(value_129)
                                    value_131 = _Vector([value_128, value_130], 2)
                                    local_t2p_l222_6f0d581dde_131 = _Cell(value_131)
                                    value_133 = local_t2p_l222_6f0d581dde_131
                                    value_134 = value_133
                                    value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_123, value_124, value_134, "wrap", True, True)
                                    value_122 = value_135
                                else:
                                    value_136 = local_t2p_l216_8c17a7d239_39
                                    value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_136, True)
                                    value_138 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_137, "value", True)
                                    value_122 = value_138
                                value_139 = _Cell(value_122)
                                value_140 = _Vector([value_117, value_119, value_139], 3)
                                local_t2p_l223_5ab93ccfa9_140 = _Cell(value_140)
                                value_142 = local_t2p_l223_5ab93ccfa9_140
                                value_143 = value_142
                                value_144 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_114, value_115, value_143, "putProp", True, True)
                        value_34()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_145():
                            nonlocal local_t2p_l207_f203ca8f52_3, local_t2p_l208_22c452a454_4, local_t2p_l209_724b6680cc_5, local_t2p_l210_0f00f135c2_6, local_t2p_l214_0cab2ba1c0_27
                            value_146 = local_t2p_l213_82c75efeee_24
                            value_147 = local_t2p_l214_0cab2ba1c0_27
                            value_148 = value_147 + 1.0
                            value_149 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_146, value_148, True)
                            local_t2p_l214_0cab2ba1c0_27 = value_149
                        value_145()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_30:
                if value_30.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l224_cf6aece5de_149 = _Cell(value_30.value)
                    value_151 = None
                    try:
                        try:
                            def value_153():
                                nonlocal local_t2p_l207_f203ca8f52_3, local_t2p_l208_22c452a454_4, local_t2p_l209_724b6680cc_5, local_t2p_l210_0f00f135c2_6, local_t2p_l214_0cab2ba1c0_27
                                value_154 = local_t2p_l213_82c75efeee_24
                                value_155 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_154, True)
                            value_153()
                        except _Thrown as value_152:
                            if value_152.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l225_a8efe57cb0_155 = _Cell(value_152.value)
                            else:
                                raise
                    except BaseException as value_152:
                        value_151 = value_152
                    if not isinstance(value_151, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_151):
                                pass
                        except BaseException as value_152:
                            value_151 = value_152
                    if value_151 is not None:
                        raise value_151
                    value_157 = local_t2p_l224_cf6aece5de_149._value if not local_t2p_l224_cf6aece5de_149._state else local_t2p_l224_cf6aece5de_149.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_157, True)
                else:
                    raise
        except BaseException as value_30:
            value_29 = value_30
        if not isinstance(value_29, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_29):
                    value_158 = local_t2p_l213_82c75efeee_24
                    value_159 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_158, True)
            except BaseException as value_30:
                value_29 = value_30
        if value_29 is not None:
            raise value_29
        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_160)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2291b0450a = False
def fn____npm_cache_packages_e149b34141797f1bdf_2291b0450a(state, local_t2p_l593_49880a0aff_0, local_t2p_l594_2eb9e74e20_1, local_t2p_l595_702cd2a90c_2, local_t2p_l596_a29b823e1a_3, local_t2p_l597_1c17ea01e4_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2291b0450a"
    if not _by_value:
        local_t2p_l596_a29b823e1a_3 = local_t2p_l596_a29b823e1a_3._value if not local_t2p_l596_a29b823e1a_3._state else local_t2p_l596_a29b823e1a_3.get()
        local_t2p_l597_1c17ea01e4_4 = local_t2p_l597_1c17ea01e4_4._value if not local_t2p_l597_1c17ea01e4_4._state else local_t2p_l597_1c17ea01e4_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2291b0450a, unit_232313f05355, unit_71a4a3d5067f, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_a6ebd21cccb4, unit_d0e6c0871e2b, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2291b0450a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_b as unit_71a4a3d5067f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_d as unit_d0e6c0871e2b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2291b0450a = True
    try:
        def value_6():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_dc76397bbf(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_6()
            return _Function(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_dc76397bbf, invoke, clone, state._function_code(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_dc76397bbf), (state, ))
        value_7 = value_6()
        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:8658", "isPlainObject", 1.0, "function isPlainObject(o) {\n    if (isObject(o) === false)\n        return false;\n    // modified constructor\n    const ctor = o.constructor;\n    if (ctor === undefined)\n        return true;\n    if (typeof ctor !== \"function\")\n        return true;\n    // modified prototype\n    const prot = ctor.prototype;\n    if (isObject(prot) === false)\n        return false;\n    // ctor doesn't have static `isPrototypeOf`\n    if (Object.prototype.hasOwnProperty.call(prot, \"isPrototypeOf\") === false) {\n        return false;\n    }\n    return true;\n}", True, True, value_7, True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l597_1c17ea01e4_4
        value_11 = _Cell(value_10)
        value_12 = _Vector([value_11], 1)
        local_t2p_l598_9c43c683aa_12 = _Cell(value_12)
        value_14 = local_t2p_l598_9c43c683aa_12
        value_15 = value_14
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_15, "isPlainObject", True, True)
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        value_18 = not (value_17)
        value_19 = value_18
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_20, True)
        if value_21:
            value_22 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_23 = "Invalid input to safeExtend: expected a plain object"
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
            value_25 = _Cell(value_24)
            value_26 = _Vector([value_25], 1)
            local_t2p_l599_5709d435a3_26 = _Cell(value_26)
            value_28 = local_t2p_l599_5709d435a3_26
            value_29 = value_28
            value_30 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_22, value_29, True)
            raise _Thrown("_exception_e18b50ad06c684", value_30, True)
        else:
            pass
        def value_31():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_31()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f), (state, ))
        value_32 = value_31()
        value_33 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:11451", "clone", 3.0, "function clone(inst, def, params) {\n    const cl = new inst._zod.constr(def ?? inst._zod.def);\n    if (!def || params?.parent)\n        cl._zod.parent = inst;\n    return cl;\n}", True, True, value_32, True)
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_35 = local_t2p_l596_a29b823e1a_3
        value_36 = _Cell(value_35)
        def value_37():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_37()
            return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_9cfeb84007), (state, ))
        value_38 = value_37()
        value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:6525", "mergeDefs", 0.0, "function mergeDefs(...defs) {\n    const mergedDescriptors = {};\n    for (const def of defs) {\n        const descriptors = Object.getOwnPropertyDescriptors(def);\n        Object.assign(mergedDescriptors, descriptors);\n    }\n    return Object.defineProperties({}, mergedDescriptors);\n}", True, True, value_38, True)
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_41 = local_t2p_l596_a29b823e1a_3
        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_41, "_zod", True)
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "def", True)
        value_44 = _Cell(value_43)
        value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l600_fe6a3b0fe8_45 = value_45
        value_47 = local_t2p_l600_fe6a3b0fe8_45
        def value_48():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_ae15129cf3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_48()
            return _Function(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_ae15129cf3, invoke, clone, state._function_code(unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_ae15129cf3), (state, ))
        value_49 = value_48()
        value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:16846", "extended", 2.0, "function extended(schema, shape) {\n    const newShape = {};\n    mirrorShape(newShape, schema, Reflect.ownKeys(sourceShape(schema)));\n    mirrorProps(newShape, shape);\n    return newShape;\n}", True, True, value_49, True)
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        def value_52():
            nonlocal local_t2p_l596_a29b823e1a_3, local_t2p_l597_1c17ea01e4_4
            value_53 = local_t2p_l596_a29b823e1a_3
            value_54 = _Cell(value_53)
            value_55 = local_t2p_l597_1c17ea01e4_4
            value_56 = _Cell(value_55)
            value_57 = _Vector([value_54, value_56], 2)
            local_t2p_l601_17bd24895f_57 = _Cell(value_57)
            value_59 = local_t2p_l601_17bd24895f_57
            value_60 = value_59
            return value_60
        value_61 = value_52()
        value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_50, value_51, value_61, "extended", True, True)
        value_63 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_47, "shape", value_62, True)
        value_64 = local_t2p_l600_fe6a3b0fe8_45
        value_65 = value_64
        value_66 = _Cell(value_65)
        value_67 = _Vector([value_44, value_66], 2)
        local_t2p_l602_35ad8f350d_67 = _Cell(value_67)
        value_69 = local_t2p_l602_35ad8f350d_67
        value_70 = value_69
        value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_39, value_40, value_70, "mergeDefs", True, True)
        value_72 = _Cell(value_71)
        value_73 = _Vector([value_36, value_72], 2)
        local_t2p_l603_659002e41b_73 = _Cell(value_73)
        value_75 = local_t2p_l603_659002e41b_73
        value_76 = value_75
        value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_33, value_34, value_76, "clone", True, True)
        raise _Return(value_77)
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_78)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0c0e2642bd = False
def fn____npm_cache_packages_e149b34141797f1bdf_0c0e2642bd(state, local_t2p_l706_09657225a7_0, local_t2p_l707_808941561b_1, local_t2p_l708_5e30f2c0b4_2, local_t2p_l709_b1faa52625_3, local_t2p_l710_4392852b6a_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0c0e2642bd"
    if not _by_value:
        local_t2p_l709_b1faa52625_3 = local_t2p_l709_b1faa52625_3._value if not local_t2p_l709_b1faa52625_3._state else local_t2p_l709_b1faa52625_3.get()
        local_t2p_l710_4392852b6a_4 = local_t2p_l710_4392852b6a_4._value if not local_t2p_l710_4392852b6a_4._state else local_t2p_l710_4392852b6a_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c0e2642bd, unit_51fda80c043a, unit_62b9d80a1bba, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c0e2642bd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_4 as unit_62b9d80a1bba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c0e2642bd = True
    try:
        value_6 = local_t2p_l710_4392852b6a_4
        local_t2p_l711_e6ca9a797e_6 = value_6
        value_8 = local_t2p_l711_e6ca9a797e_6
        value_9 = "map"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l712_bf83713cf2_11 = value_11
        value_13 = local_t2p_l711_e6ca9a797e_6
        value_14 = local_t2p_l712_bf83713cf2_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l713_5ca124dbfe_15 = value_15
        value_17 = local_t2p_l713_5ca124dbfe_15
        value_18 = local_t2p_l711_e6ca9a797e_6
        value_19 = local_t2p_l712_bf83713cf2_11
        value_20 = local_t2p_l709_b1faa52625_3
        value_21 = _Cell(value_20)
        def value_22(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_b6af437abc(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                return value_22(value_25)
            return _Function(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_b6af437abc, invoke, clone, state._function_code(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_b6af437abc), (state, capture0,))
        value_26 = value_22(value_21)
        value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(iss) => {\n        var _a;\n        (_a = iss).path ?? (_a.path = []);\n        iss.path.unshift(path);\n        return iss;\n    }", False, True, value_26, True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_28], 1)
        local_t2p_l714_8cfc59fefb_29 = _Cell(value_29)
        value_31 = local_t2p_l714_8cfc59fefb_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_32, True)
        value_34 = value_33
        return value_34
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_35
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_882bbb08cb = False
def fn____npm_cache_packages_e149b34141797f1bdf_882bbb08cb(state, local_t2p_l875_a1e9e482e6_0, local_t2p_l876_47a0f54ff9_1, local_t2p_l877_419d30831f_2, local_t2p_l878_8a378dbd45_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_882bbb08cb"
    if not _by_value:
        local_t2p_l878_8a378dbd45_3 = local_t2p_l878_8a378dbd45_3._value if not local_t2p_l878_8a378dbd45_3._state else local_t2p_l878_8a378dbd45_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_882bbb08cb, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_882bbb08cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_882bbb08cb = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
        local_t2p_l879_00509f165a_5 = value_5
        value_7 = local_t2p_l879_00509f165a_5
        value_8 = "isArray"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l880_52670afae0_10 = value_10
        value_12 = local_t2p_l879_00509f165a_5
        value_13 = local_t2p_l880_52670afae0_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l881_b4a7eb71be_14 = value_14
        value_16 = local_t2p_l881_b4a7eb71be_14
        value_17 = local_t2p_l879_00509f165a_5
        value_18 = local_t2p_l880_52670afae0_10
        value_19 = local_t2p_l878_8a378dbd45_3
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l882_9d551eadc5_21 = _Cell(value_21)
        value_23 = local_t2p_l882_9d551eadc5_21
        value_24 = value_23
        value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_24, True)
        value_26 = value_25
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
        if value_27:
            value_28 = "array"
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
            return value_29
        else:
            pass
        value_30 = local_t2p_l878_8a378dbd45_3
        value_31 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_30, True)
        value_32 = value_31
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
        value_34 = "string"
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
        value_36 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_33, value_35, True)
        value_37 = value_36
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_38, True)
        if value_39:
            value_40 = "string"
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
            return value_41
        else:
            pass
        value_42 = "unknown"
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
        return value_43
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_44
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cd57e3d41a = False
def fn____npm_cache_packages_e149b34141797f1bdf_cd57e3d41a(state, local_t2p_l927_7bd715d3ff_0, local_t2p_l928_9ea648a8e3_1, local_t2p_l929_04d031ed53_2, local_t2p_l930_8fc8a77fd2_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cd57e3d41a"
    if not _by_value:
        local_t2p_l930_8fc8a77fd2_3 = local_t2p_l930_8fc8a77fd2_3._value if not local_t2p_l930_8fc8a77fd2_3._state else local_t2p_l930_8fc8a77fd2_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd57e3d41a, unit_377699ecef4b, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_ad57b99a2732, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd57e3d41a:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_5 as unit_ad57b99a2732
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd57e3d41a = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l931_ee078de018_5 = value_5
        value_7 = local_t2p_l931_ee078de018_5
        value_8 = "entries"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l932_91bedf4b7a_10 = value_10
        value_12 = local_t2p_l931_ee078de018_5
        value_13 = local_t2p_l932_91bedf4b7a_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l933_33669da8e1_14 = value_14
        value_16 = local_t2p_l933_33669da8e1_14
        value_17 = local_t2p_l931_ee078de018_5
        value_18 = local_t2p_l932_91bedf4b7a_10
        value_19 = local_t2p_l930_8fc8a77fd2_3
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l934_aad8be63d6_21 = _Cell(value_21)
        value_23 = local_t2p_l934_aad8be63d6_21
        value_24 = value_23
        value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_24, True)
        value_26 = value_25
        local_t2p_l935_a115a2bb49_26 = value_26
        value_28 = local_t2p_l935_a115a2bb49_26
        value_29 = "filter"
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_28, value_30, True)
        local_t2p_l936_06c9f58fca_31 = value_31
        value_33 = local_t2p_l935_a115a2bb49_26
        value_34 = local_t2p_l936_06c9f58fca_31
        value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_33, value_34, True)
        local_t2p_l937_05a72c8605_35 = value_35
        value_37 = local_t2p_l937_05a72c8605_35
        value_38 = local_t2p_l935_a115a2bb49_26
        value_39 = local_t2p_l936_06c9f58fca_31
        def value_40():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_5a35c7f53f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_40()
            return _Function(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_5a35c7f53f, invoke, clone, state._function_code(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_5a35c7f53f), (state, ))
        value_41 = value_40()
        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "([k, _]) => {\n        // return true if NaN, meaning it's not a number, thus a string key\n        return Number.isNaN(Number.parseInt(k, 10));\n    }", False, True, value_41, True)
        value_43 = _Cell(value_42)
        value_44 = _Vector([value_43], 1)
        local_t2p_l938_4acf75f896_44 = _Cell(value_44)
        value_46 = local_t2p_l938_4acf75f896_44
        value_47 = value_46
        value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_37, value_38, value_39, value_47, True)
        value_49 = value_48
        local_t2p_l939_cbe7f05893_49 = value_49
        value_51 = local_t2p_l939_cbe7f05893_49
        value_52 = "map"
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
        value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_51, value_53, True)
        local_t2p_l940_d44095e315_54 = value_54
        value_56 = local_t2p_l939_cbe7f05893_49
        value_57 = local_t2p_l940_d44095e315_54
        value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_56, value_57, True)
        local_t2p_l941_c4eb588b19_58 = value_58
        value_60 = local_t2p_l941_c4eb588b19_58
        value_61 = local_t2p_l939_cbe7f05893_49
        value_62 = local_t2p_l940_d44095e315_54
        def value_63():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_1dc2913ecb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_63()
            return _Function(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_1dc2913ecb, invoke, clone, state._function_code(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_1dc2913ecb), (state, ))
        value_64 = value_63()
        value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(el) => el[1]", False, True, value_64, True)
        value_66 = _Cell(value_65)
        value_67 = _Vector([value_66], 1)
        local_t2p_l942_ac09700e8a_67 = _Cell(value_67)
        value_69 = local_t2p_l942_ac09700e8a_67
        value_70 = value_69
        value_71 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_60, value_61, value_62, value_70, True)
        value_72 = value_71
        return value_72
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_73
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8eb24881af = False
def fn____npm_cache_packages_e149b34141797f1bdf_8eb24881af(state, local_t2p_l1305_e2e8581b30_0, local_t2p_l1306_3a991e7162_1, local_t2p_l1307_19d812566a_2, local_t2p_l1308_189a6aafe6_3, local_t2p_l1309_270e541cf8_4, local_t2p_l1310_3613d8cd44_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8eb24881af"
    if not _by_value:
        local_t2p_l1305_e2e8581b30_0 = local_t2p_l1305_e2e8581b30_0._value if not local_t2p_l1305_e2e8581b30_0._state else local_t2p_l1305_e2e8581b30_0.get()
        local_t2p_l1306_3a991e7162_1 = local_t2p_l1306_3a991e7162_1._value if not local_t2p_l1306_3a991e7162_1._state else local_t2p_l1306_3a991e7162_1.get()
        local_t2p_l1307_19d812566a_2 = local_t2p_l1307_19d812566a_2._value if not local_t2p_l1307_19d812566a_2._state else local_t2p_l1307_19d812566a_2.get()
        local_t2p_l1308_189a6aafe6_3 = local_t2p_l1308_189a6aafe6_3._value if not local_t2p_l1308_189a6aafe6_3._state else local_t2p_l1308_189a6aafe6_3.get()
        local_t2p_l1309_270e541cf8_4 = local_t2p_l1309_270e541cf8_4._value if not local_t2p_l1309_270e541cf8_4._state else local_t2p_l1309_270e541cf8_4.get()
        local_t2p_l1310_3613d8cd44_5 = local_t2p_l1310_3613d8cd44_5._value if not local_t2p_l1310_3613d8cd44_5._state else local_t2p_l1310_3613d8cd44_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8eb24881af, unit_a87369164ae0
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8eb24881af:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_7 as unit_a87369164ae0
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8eb24881af = True
    try:
        value_7 = local_t2p_l1305_e2e8581b30_0
        value_8 = local_t2p_l1306_3a991e7162_1
        value_9 = local_t2p_l1310_3613d8cd44_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1307_19d812566a_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1308_189a6aafe6_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1309_270e541cf8_4
        value_16 = _Cell(value_15)
        value_17 = unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_fea3c1313d(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dea4a54694 = False
def fn____npm_cache_packages_e149b34141797f1bdf_dea4a54694(state, local_t2p_l1535_5856fc5108_0, local_t2p_l1536_d8bb7059b9_1, local_t2p_l1537_806582c30e_2, local_t2p_l1538_ad9b9c5e2f_3, local_t2p_l1539_13f4ece946_4, local_t2p_l1540_6320537a83_5, local_t2p_l1541_ba1e5be0e1_6, local_t2p_l1542_f50184dca6_7, local_t2p_l1543_5841177602_8, local_t2p_l1544_fd520a9449_9, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dea4a54694"
    if not _by_value:
        local_t2p_l1535_5856fc5108_0 = local_t2p_l1535_5856fc5108_0._value if not local_t2p_l1535_5856fc5108_0._state else local_t2p_l1535_5856fc5108_0.get()
        local_t2p_l1536_d8bb7059b9_1 = local_t2p_l1536_d8bb7059b9_1._value if not local_t2p_l1536_d8bb7059b9_1._state else local_t2p_l1536_d8bb7059b9_1.get()
        local_t2p_l1542_f50184dca6_7 = local_t2p_l1542_f50184dca6_7._value if not local_t2p_l1542_f50184dca6_7._state else local_t2p_l1542_f50184dca6_7.get()
        local_t2p_l1543_5841177602_8 = local_t2p_l1543_5841177602_8._value if not local_t2p_l1543_5841177602_8._state else local_t2p_l1543_5841177602_8.get()
        local_t2p_l1544_fd520a9449_9 = local_t2p_l1544_fd520a9449_9._value if not local_t2p_l1544_fd520a9449_9._state else local_t2p_l1544_fd520a9449_9.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dea4a54694, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dea4a54694:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dea4a54694 = True
    try:
        value_11 = local_t2p_l1536_d8bb7059b9_1
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11, True)
        local_t2p_l1545_5900c977cb_12 = value_12
        value_14 = local_t2p_l1545_5900c977cb_12
        value_15 = value_14.tag
        value_16 = value_15 == 0
        value_17 = value_16
        if not value_16:
            value_18 = local_t2p_l1545_5900c977cb_12
            value_19 = value_18.tag
            value_20 = value_19 == 1
            value_17 = value_20
        if value_17:
            value_22 = local_t2p_l1535_5856fc5108_0
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_24 = _Vector([], 0)
            local_t2p_l1546_4e29da307b_24 = _Cell(value_24)
            value_26 = local_t2p_l1546_4e29da307b_24
            value_27 = value_26
            value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_22, value_23, value_27, "getter", True, True)
            local_t2p_l1547_fc82b9e6d7_28 = value_28
            value_30 = local_t2p_l1536_d8bb7059b9_1
            value_31 = local_t2p_l1547_fc82b9e6d7_28
            value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_30, value_31, True)
            value_33 = local_t2p_l1547_fc82b9e6d7_28
            value_34 = value_33
            value_35 = value_34
            value_21 = value_35
        else:
            value_36 = local_t2p_l1545_5900c977cb_12
            value_21 = value_36
        value_37 = value_21
        value_38 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l1548_6a253081ef_38 = value_38
        value_40 = local_t2p_l1548_6a253081ef_38
        value_41 = "set"
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
        value_43 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_40, value_42, True)
        local_t2p_l1549_3e30524fd5_43 = value_43
        value_45 = local_t2p_l1548_6a253081ef_38
        value_46 = local_t2p_l1549_3e30524fd5_43
        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_45, value_46, True)
        local_t2p_l1550_3ce6083f5f_47 = value_47
        value_49 = local_t2p_l1550_3ce6083f5f_47
        value_50 = local_t2p_l1548_6a253081ef_38
        value_51 = local_t2p_l1549_3e30524fd5_43
        value_52 = local_t2p_l1536_d8bb7059b9_1
        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52, True)
        value_54 = _Cell(value_53)
        value_55 = local_t2p_l1542_f50184dca6_7
        value_56 = _Cell(value_55)
        value_57 = local_t2p_l1543_5841177602_8
        value_58 = _Cell(value_57)
        value_59 = local_t2p_l1544_fd520a9449_9
        value_60 = _Cell(value_59)
        value_61 = _Vector([value_54, value_56, value_58, value_60], 4)
        local_t2p_l1551_ca47dee3aa_61 = _Cell(value_61)
        value_63 = local_t2p_l1551_ca47dee3aa_61
        value_64 = value_63
        value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_49, value_50, value_51, value_64, True)
        value_66 = value_65
        return value_66
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_67
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6e9a544b27 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6e9a544b27(state, local_t2p_l1600_5e2900c696_0, local_t2p_l1601_90253dd017_1, local_t2p_l1602_96c3d7e989_2, local_t2p_l1603_f1dcd035a8_3, local_t2p_l1604_f70011fe1b_4, local_t2p_l1605_60750d9a57_5, local_t2p_l1606_9baef8b129_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6e9a544b27"
    if not _by_value:
        local_t2p_l1600_5e2900c696_0 = local_t2p_l1600_5e2900c696_0._value if not local_t2p_l1600_5e2900c696_0._state else local_t2p_l1600_5e2900c696_0.get()
        local_t2p_l1601_90253dd017_1 = local_t2p_l1601_90253dd017_1._value if not local_t2p_l1601_90253dd017_1._state else local_t2p_l1601_90253dd017_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e9a544b27, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e9a544b27:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e9a544b27 = True
    try:
        value_8 = local_t2p_l1601_90253dd017_1
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        local_t2p_l1607_c66fa577de_9 = value_9
        value_11 = local_t2p_l1607_c66fa577de_9
        value_12 = value_11.tag
        value_13 = value_12 == 0
        value_14 = value_13
        if not value_13:
            value_15 = local_t2p_l1607_c66fa577de_9
            value_16 = value_15.tag
            value_17 = value_16 == 1
            value_14 = value_17
        if value_14:
            value_19 = local_t2p_l1600_5e2900c696_0
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_21 = _Vector([], 0)
            local_t2p_l1608_e83a8139ff_21 = _Cell(value_21)
            value_23 = local_t2p_l1608_e83a8139ff_21
            value_24 = value_23
            value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_19, value_20, value_24, "getter", True, True)
            local_t2p_l1609_1393d963e2_25 = value_25
            value_27 = local_t2p_l1601_90253dd017_1
            value_28 = local_t2p_l1609_1393d963e2_25
            value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_27, value_28, True)
            value_30 = local_t2p_l1609_1393d963e2_25
            value_31 = value_30
            value_32 = value_31
            value_18 = value_32
        else:
            value_33 = local_t2p_l1607_c66fa577de_9
            value_18 = value_33
        value_34 = value_18
        value_35 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l1610_c5bb484954_35 = value_35
        value_37 = local_t2p_l1610_c5bb484954_35
        value_38 = "ownKeys"
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
        value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_37, value_39, True)
        local_t2p_l1611_a7bad2e2da_40 = value_40
        value_42 = local_t2p_l1610_c5bb484954_35
        value_43 = local_t2p_l1611_a7bad2e2da_40
        value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_42, value_43, True)
        local_t2p_l1612_1332455529_44 = value_44
        value_46 = local_t2p_l1612_1332455529_44
        value_47 = local_t2p_l1610_c5bb484954_35
        value_48 = local_t2p_l1611_a7bad2e2da_40
        value_49 = local_t2p_l1601_90253dd017_1
        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49, True)
        value_51 = _Cell(value_50)
        value_52 = _Vector([value_51], 1)
        local_t2p_l1613_74a1aac59d_52 = _Cell(value_52)
        value_54 = local_t2p_l1613_74a1aac59d_52
        value_55 = value_54
        value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_46, value_47, value_48, value_55, True)
        value_57 = value_56
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f = False
def fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f(state, local_t2p_l1695_0aae7a2891_0, local_t2p_l1696_7c082f9cd6_1, local_t2p_l1697_c311290fba_2, local_t2p_l1698_874b103f2b_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f"
    if not _by_value:
        local_t2p_l1695_0aae7a2891_0 = local_t2p_l1695_0aae7a2891_0._value if not local_t2p_l1695_0aae7a2891_0._state else local_t2p_l1695_0aae7a2891_0.get()
        local_t2p_l1696_7c082f9cd6_1 = local_t2p_l1696_7c082f9cd6_1._value if not local_t2p_l1696_7c082f9cd6_1._state else local_t2p_l1696_7c082f9cd6_1.get()
        local_t2p_l1698_874b103f2b_3 = local_t2p_l1698_874b103f2b_3._value if not local_t2p_l1698_874b103f2b_3._state else local_t2p_l1698_874b103f2b_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f, unit_51fda80c043a, unit_a4969f2b5aad
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d09a07a31f = True
    try:
        value_5 = local_t2p_l1696_7c082f9cd6_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1698_874b103f2b_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1695_0aae7a2891_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1698_874b103f2b_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1698_874b103f2b_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1698_874b103f2b_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_396d7db8f2(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_faf22d7a5a = False
def fn____npm_cache_packages_e149b34141797f1bdf_faf22d7a5a(state, local_t2p_l1708_1a9188ee38_0, local_t2p_l1709_3be538cd91_1, local_t2p_l1710_9db5d9f9de_2, local_t2p_l1711_eff5b67206_3, local_t2p_l1712_3c4a552f24_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_faf22d7a5a"
    if not _by_value:
        local_t2p_l1708_1a9188ee38_0 = local_t2p_l1708_1a9188ee38_0._value if not local_t2p_l1708_1a9188ee38_0._state else local_t2p_l1708_1a9188ee38_0.get()
        local_t2p_l1709_3be538cd91_1 = local_t2p_l1709_3be538cd91_1._value if not local_t2p_l1709_3be538cd91_1._state else local_t2p_l1709_3be538cd91_1.get()
        local_t2p_l1710_9db5d9f9de_2 = local_t2p_l1710_9db5d9f9de_2._value if not local_t2p_l1710_9db5d9f9de_2._state else local_t2p_l1710_9db5d9f9de_2.get()
        local_t2p_l1712_3c4a552f24_4 = local_t2p_l1712_3c4a552f24_4._value if not local_t2p_l1712_3c4a552f24_4._state else local_t2p_l1712_3c4a552f24_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_faf22d7a5a, unit_377699ecef4b, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_faf22d7a5a:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_faf22d7a5a = True
    try:
        value_6 = local_t2p_l1708_1a9188ee38_0
        value_7 = local_t2p_l1712_3c4a552f24_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1709_3be538cd91_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1710_9db5d9f9de_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1712_3c4a552f24_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_b62d886034(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_74f7f87a74 = False
def fn____npm_cache_packages_e149b34141797f1bdf_74f7f87a74(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_74f7f87a74"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_74f7f87a74, unit_73e301235121, unit_8fb20d2375d2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_74f7f87a74:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_74f7f87a74 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_47560a9dfb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_47560a9dfb, invoke, clone, state._function_code(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_47560a9dfb), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:239", "assertIs", 1.0, "function assertIs(_arg) { }", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_555af3f11c = False
def fn____npm_cache_packages_e149b34141797f1bdf_555af3f11c(state, local_t2p_l2068_5377bab668_0, local_t2p_l2069_8a3b829e20_1, local_t2p_l2070_dfad6d69bb_2, local_t2p_l2071_b6da5a1728_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_555af3f11c"
    if not _by_value:
        local_t2p_l2068_5377bab668_0 = local_t2p_l2068_5377bab668_0._value if not local_t2p_l2068_5377bab668_0._state else local_t2p_l2068_5377bab668_0.get()
        local_t2p_l2069_8a3b829e20_1 = local_t2p_l2069_8a3b829e20_1._value if not local_t2p_l2069_8a3b829e20_1._state else local_t2p_l2069_8a3b829e20_1.get()
        local_t2p_l2071_b6da5a1728_3 = local_t2p_l2071_b6da5a1728_3._value if not local_t2p_l2071_b6da5a1728_3._state else local_t2p_l2071_b6da5a1728_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_555af3f11c, unit_51fda80c043a, unit_961bc577af81
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_555af3f11c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_0 as unit_961bc577af81
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_555af3f11c = True
    try:
        value_5 = local_t2p_l2069_8a3b829e20_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2071_b6da5a1728_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2068_5377bab668_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2071_b6da5a1728_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2071_b6da5a1728_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_8a3bb2d0c8(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_83a6233657 = False
def fn____npm_cache_packages_e149b34141797f1bdf_83a6233657(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_83a6233657"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_83a6233657, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_83a6233657:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_83a6233657 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_555af3f11c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_555af3f11c, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_555af3f11c), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:684", "joinValues", 1.0, "function joinValues(array, separator = \"|\") {\n    return array.map((val) => stringifyPrimitive(val)).join(separator);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4f23067be1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4f23067be1(state, local_t2p_l2084_d8c24e59da_0, local_t2p_l2085_1636a98ccb_1, local_t2p_l2086_1afdb1e639_2, local_t2p_l2087_7ab6240dc0_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4f23067be1"
    if not _by_value:
        local_t2p_l2084_d8c24e59da_0 = local_t2p_l2084_d8c24e59da_0._value if not local_t2p_l2084_d8c24e59da_0._state else local_t2p_l2084_d8c24e59da_0.get()
        local_t2p_l2085_1636a98ccb_1 = local_t2p_l2085_1636a98ccb_1._value if not local_t2p_l2085_1636a98ccb_1._state else local_t2p_l2085_1636a98ccb_1.get()
        local_t2p_l2087_7ab6240dc0_3 = local_t2p_l2087_7ab6240dc0_3._value if not local_t2p_l2087_7ab6240dc0_3._state else local_t2p_l2087_7ab6240dc0_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f23067be1, unit_46f88973b4bb, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f23067be1:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_6 as unit_46f88973b4bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f23067be1 = True
    try:
        value_5 = local_t2p_l2085_1636a98ccb_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2087_7ab6240dc0_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2084_d8c24e59da_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2087_7ab6240dc0_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2087_7ab6240dc0_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_822262b72b(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d30ca47ba1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d30ca47ba1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d30ca47ba1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d30ca47ba1, unit_73e301235121, unit_a6ebd21cccb4
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d30ca47ba1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d30ca47ba1 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_c8f9c9bbeb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_c8f9c9bbeb, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_c8f9c9bbeb), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:11337", "escapeRegex", 1.0, "function escapeRegex(str) {\n    return str.replace(/[.*+?^${}()|[\\]\\\\]/g, \"\\\\$&\");\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fb623eef58 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fb623eef58(state, local_t2p_l2136_a5b7911545_0, local_t2p_l2137_bb41b57ae8_1, local_t2p_l2138_70ba8f31e4_2, local_t2p_l2139_af7692fc3a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fb623eef58"
    if not _by_value:
        local_t2p_l2136_a5b7911545_0 = local_t2p_l2136_a5b7911545_0._value if not local_t2p_l2136_a5b7911545_0._state else local_t2p_l2136_a5b7911545_0.get()
        local_t2p_l2137_bb41b57ae8_1 = local_t2p_l2137_bb41b57ae8_1._value if not local_t2p_l2137_bb41b57ae8_1._state else local_t2p_l2137_bb41b57ae8_1.get()
        local_t2p_l2139_af7692fc3a_3 = local_t2p_l2139_af7692fc3a_3._value if not local_t2p_l2139_af7692fc3a_3._state else local_t2p_l2139_af7692fc3a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fb623eef58, unit_51fda80c043a, unit_71a4a3d5067f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fb623eef58:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_b as unit_71a4a3d5067f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fb623eef58 = True
    try:
        value_5 = local_t2p_l2137_bb41b57ae8_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2139_af7692fc3a_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2136_a5b7911545_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2139_af7692fc3a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_dd0d8c1ec5(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c0368d5dc7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c0368d5dc7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c0368d5dc7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0368d5dc7, unit_73e301235121, unit_a4969f2b5aad
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0368d5dc7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0368d5dc7 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_88e25fd08d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_88e25fd08d, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_88e25fd08d), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:17299", "merge", 2.0, "function merge(a, b) {\n    if (!b?._zod?.def) {\n        throw new Error(\"Invalid input to merge: expected an object schema. To merge a plain shape, use `.extend()`.\");\n    }\n    if (a._zod.def.checks?.length) {\n        throw new Error(\".merge() cannot be used on object schemas containing refinements. Use .safeExtend() instead.\");\n    }\n    const newShape = {};\n    mirrorShape(newShape, a, Reflect.ownKeys(sourceShape(a)));\n    mirrorShape(newShape, b, Reflect.ownKeys(sourceShape(b)));\n    const def = mergeDefs(a._zod.def, {\n        shape: newShape,\n        get catchall() {\n            return b._zod.def.catchall;\n        },\n        checks: b._zod.def.checks ?? [],\n    });\n    return clone(a, def);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2403192779 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2403192779(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2403192779"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2403192779, unit_73e301235121, unit_8fb20d2375d2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2403192779:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2403192779 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_3ab9f93fa9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_3ab9f93fa9, invoke, clone, state._function_code(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_3ab9f93fa9), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:24810", "issue", 0.0, "function issue(...args) {\n    const [iss, input, inst] = args;\n    if (typeof iss === \"string\") {\n        return {\n            message: iss,\n            code: \"custom\",\n            input,\n            inst,\n        };\n    }\n    return { ...iss };\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a9893bbfde = False
def fn____npm_cache_packages_e149b34141797f1bdf_a9893bbfde(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a9893bbfde"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a9893bbfde, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a9893bbfde:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a9893bbfde = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "captureStackTrace", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6326c9476a = False
def fn____npm_cache_packages_e149b34141797f1bdf_6326c9476a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6326c9476a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6326c9476a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6326c9476a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6326c9476a = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "NUMBER_FORMAT_RANGES", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
