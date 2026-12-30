# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_68426825a9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_68426825a9(state, local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_2, local_t2p_l30_f4b3324412_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_68426825a9"
    if not _by_value:
        local_t2p_l30_f4b3324412_3 = local_t2p_l30_f4b3324412_3._value if not local_t2p_l30_f4b3324412_3._state else local_t2p_l30_f4b3324412_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_68426825a9, unit_0fd696333616, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_9418e6777684, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_68426825a9:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_c as unit_9418e6777684
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_68426825a9 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "opts", False, True)
        local_t2p_l31_c45a39a612_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "qualified", False, True)
        local_t2p_l32_adacdc6612_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "timeRegex", False, True)
        local_t2p_l33_2273933e52_9 = value_9
        value_11 = local_t2p_l31_c45a39a612_5
        value_12 = "Z"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = _Cell(value_13)
        value_15 = _Vector([value_14], 1)
        local_t2p_l34_ff37ecc8ca_15 = _Cell(value_15)
        value_17 = local_t2p_l34_ff37ecc8ca_15
        value_18 = value_17
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_18, True)
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_19, True)
        value_21 = local_t2p_l30_f4b3324412_3
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "offset", True)
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_22, True)
        if value_23:
            value_24 = local_t2p_l31_c45a39a612_5
            value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24, True)
            local_t2p_l35_b2aa569bbd_25 = value_25
            value_27 = local_t2p_l35_b2aa569bbd_25
            value_28 = "push"
            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
            value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_27, value_29, True)
            local_t2p_l36_817f2a98e4_30 = value_30
            value_32 = local_t2p_l35_b2aa569bbd_25
            value_33 = local_t2p_l36_817f2a98e4_30
            value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_32, value_33, True)
            local_t2p_l37_91a9f6584d_34 = value_34
            value_36 = local_t2p_l37_91a9f6584d_34
            value_37 = local_t2p_l35_b2aa569bbd_25
            value_38 = local_t2p_l36_817f2a98e4_30
            value_39 = "([+-](?:[01]\\d|2[0-3]):[0-5]\\d)"
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
            value_41 = _Cell(value_40)
            value_42 = _Vector([value_41], 1)
            local_t2p_l38_1ba6fabe56_42 = _Cell(value_42)
            value_44 = local_t2p_l38_1ba6fabe56_42
            value_45 = value_44
            value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_36, value_37, value_38, value_45, True)
            value_47 = value_46
        else:
            pass
        value_48 = local_t2p_l32_adacdc6612_7
        value_49 = ""
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
        def value_51():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_1b8ce3e1e1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_51()
            return _Function(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_1b8ce3e1e1, invoke, clone, state._function_code(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_1b8ce3e1e1), (state, ))
        value_52 = value_51()
        value_53 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:8201", "timeSource", 1.0, "function timeSource(args) {\n    const hhmm = `(?:[01]\\\\d|2[0-3]):[0-5]\\\\d`;\n    const regex = typeof args.precision === \"number\"\n        ? args.precision === -1\n            ? `${hhmm}`\n            : args.precision === 0\n                ? `${hhmm}:[0-5]\\\\d`\n                : `${hhmm}:[0-5]\\\\d\\\\.\\\\d{${args.precision}}`\n        : args.seconds\n            ? `${hhmm}:[0-5]\\\\d(?:\\\\.\\\\d+)?`\n            : `${hhmm}(?::[0-5]\\\\d(?:\\\\.\\\\d+)?)?`;\n    return regex;\n}", True, True, value_52, True)
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_55 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l39_f5e4bdac94_55 = value_55
        value_57 = local_t2p_l39_f5e4bdac94_55
        value_58 = local_t2p_l30_f4b3324412_3
        value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_58, "precision", True)
        value_60 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_57, "precision", value_59, True)
        value_61 = local_t2p_l39_f5e4bdac94_55
        value_62 = True
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
        value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_61, "seconds", value_63, True)
        value_65 = local_t2p_l39_f5e4bdac94_55
        value_66 = value_65
        value_67 = _Cell(value_66)
        value_68 = _Vector([value_67], 1)
        local_t2p_l40_8779ef86a9_68 = _Cell(value_68)
        value_70 = local_t2p_l40_8779ef86a9_68
        value_71 = value_70
        value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_53, value_54, value_71, "timeSource", True, True)
        value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_72, True)
        value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_50, value_73, True)
        value_75 = "(?:"
        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
        value_77 = local_t2p_l31_c45a39a612_5
        value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77, True)
        local_t2p_l41_2e65edf862_78 = value_78
        value_80 = local_t2p_l41_2e65edf862_78
        value_81 = "join"
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
        value_83 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_80, value_82, True)
        local_t2p_l42_cf6373f4d7_83 = value_83
        value_85 = local_t2p_l41_2e65edf862_78
        value_86 = local_t2p_l42_cf6373f4d7_83
        value_87 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_85, value_86, True)
        local_t2p_l43_afdf41e8b9_87 = value_87
        value_89 = local_t2p_l43_afdf41e8b9_87
        value_90 = local_t2p_l41_2e65edf862_78
        value_91 = local_t2p_l42_cf6373f4d7_83
        value_92 = "|"
        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
        value_94 = _Cell(value_93)
        value_95 = _Vector([value_94], 1)
        local_t2p_l44_98e87f3811_95 = _Cell(value_95)
        value_97 = local_t2p_l44_98e87f3811_95
        value_98 = value_97
        value_99 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_89, value_90, value_91, value_98, True)
        value_100 = value_99
        value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_100, True)
        value_102 = ")"
        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
        value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_101, value_103, True)
        value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_76, value_104, True)
        value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_74, value_105, True)
        value_107 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_48, value_106, True)
        value_108 = local_t2p_l33_2273933e52_9
        value_109 = local_t2p_l30_f4b3324412_3
        value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_109, "local", True)
        value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_110, True)
        if value_111:
            value_113 = ""
            value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
            value_115 = local_t2p_l32_adacdc6612_7
            value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115, True)
            value_117 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_116, True)
            value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_114, value_117, True)
            value_119 = "|"
            value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_119,))
            def value_121():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_1b8ce3e1e1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_121()
                return _Function(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_1b8ce3e1e1, invoke, clone, state._function_code(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_1b8ce3e1e1), (state, ))
            value_122 = value_121()
            value_123 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:8201", "timeSource", 1.0, "function timeSource(args) {\n    const hhmm = `(?:[01]\\\\d|2[0-3]):[0-5]\\\\d`;\n    const regex = typeof args.precision === \"number\"\n        ? args.precision === -1\n            ? `${hhmm}`\n            : args.precision === 0\n                ? `${hhmm}:[0-5]\\\\d`\n                : `${hhmm}:[0-5]\\\\d\\\\.\\\\d{${args.precision}}`\n        : args.seconds\n            ? `${hhmm}:[0-5]\\\\d(?:\\\\.\\\\d+)?`\n            : `${hhmm}(?::[0-5]\\\\d(?:\\\\.\\\\d+)?)?`;\n    return regex;\n}", True, True, value_122, True)
            value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_125 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l45_43479e4ff3_125 = value_125
            value_127 = local_t2p_l45_43479e4ff3_125
            value_128 = local_t2p_l30_f4b3324412_3
            value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_128, "precision", True)
            value_130 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_127, "precision", value_129, True)
            value_131 = local_t2p_l45_43479e4ff3_125
            value_132 = value_131
            value_133 = _Cell(value_132)
            value_134 = _Vector([value_133], 1)
            local_t2p_l46_1d7e83e9bb_134 = _Cell(value_134)
            value_136 = local_t2p_l46_1d7e83e9bb_134
            value_137 = value_136
            value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_123, value_124, value_137, "timeSource", True, True)
            value_139 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_138, True)
            value_140 = ""
            value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_140,))
            value_142 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_139, value_141, True)
            value_143 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_120, value_142, True)
            value_144 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_118, value_143, True)
            value_112 = value_144
        else:
            value_145 = local_t2p_l32_adacdc6612_7
            value_146 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_145, True)
            value_112 = value_146
        value_147 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_108, value_112, True)
        value_148 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "RegExp", True, True)
        value_149 = "^"
        value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_149,))
        value_151 = state.global____npm_cache_packages_e149b34141797f1bdf_24160ac99d
        value_151 = value_151._value if not value_151._state else value_151.get()
        value_152 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_151, "dateSource", True)
        value_153 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_152, True)
        value_154 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_150, value_153, True)
        value_155 = "T(?:"
        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_155,))
        value_157 = local_t2p_l33_2273933e52_9
        value_158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_157, True)
        value_159 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_158, True)
        value_160 = ")$"
        value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_160,))
        value_162 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_159, value_161, True)
        value_163 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_156, value_162, True)
        value_164 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_154, value_163, True)
        value_165 = _Cell(value_164)
        value_166 = _Vector([value_165], 1)
        local_t2p_l47_e24738c294_166 = _Cell(value_166)
        value_168 = local_t2p_l47_e24738c294_166
        value_169 = value_168
        value_170 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_148, value_169, True)
        return value_170
        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_171
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_81c40b281b = False
def fn____npm_cache_packages_e149b34141797f1bdf_81c40b281b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_81c40b281b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_81c40b281b, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_81c40b281b:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_81c40b281b = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_7403b64ebb
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_24d9e0c386 = False
def fn____npm_cache_packages_e149b34141797f1bdf_24d9e0c386(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_24d9e0c386"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_24d9e0c386, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_24d9e0c386:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_24d9e0c386 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e75c696ace
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_75dfdb07f1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_75dfdb07f1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_75dfdb07f1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_75dfdb07f1, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_75dfdb07f1:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_75dfdb07f1 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_6899f0039f
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e32162666c = False
def fn____npm_cache_packages_e149b34141797f1bdf_e32162666c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e32162666c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e32162666c, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e32162666c:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e32162666c = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c5ffcd2bcb
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_83f4288c95 = False
def fn____npm_cache_packages_e149b34141797f1bdf_83f4288c95(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_83f4288c95"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_83f4288c95, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_83f4288c95:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_83f4288c95 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_57029946c7
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_907a9b33fe = False
def fn____npm_cache_packages_e149b34141797f1bdf_907a9b33fe(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_907a9b33fe"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_907a9b33fe, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_907a9b33fe:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_907a9b33fe = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "duration", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_403777b00e = False
def fn____npm_cache_packages_e149b34141797f1bdf_403777b00e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_403777b00e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_403777b00e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_403777b00e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_403777b00e = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "html5Email", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d5846c7f18 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d5846c7f18(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d5846c7f18"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d5846c7f18, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d5846c7f18:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d5846c7f18 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "integer", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_04618250b6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_04618250b6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_04618250b6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_04618250b6, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_04618250b6:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_04618250b6 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "sha256_base64", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_99954179ae = False
def fn____npm_cache_packages_e149b34141797f1bdf_99954179ae(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_99954179ae"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_99954179ae, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_99954179ae:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_99954179ae = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "sha512_base64url", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
