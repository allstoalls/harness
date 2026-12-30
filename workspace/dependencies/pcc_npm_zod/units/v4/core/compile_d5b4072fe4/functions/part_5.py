# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_75aea2ee24 = False
def fn____npm_cache_packages_e149b34141797f1bdf_75aea2ee24(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2, local_t2p_l27_bbe1d21ecf_3, local_t2p_l28_fa5f01525c_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_75aea2ee24"
    if not _by_value:
        local_t2p_l27_bbe1d21ecf_3 = local_t2p_l27_bbe1d21ecf_3._value if not local_t2p_l27_bbe1d21ecf_3._state else local_t2p_l27_bbe1d21ecf_3.get()
        local_t2p_l28_fa5f01525c_4 = local_t2p_l28_fa5f01525c_4._value if not local_t2p_l28_fa5f01525c_4._state else local_t2p_l28_fa5f01525c_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_75aea2ee24, unit_27fa1200fdb8, unit_2fd2b32da27f, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8b34cb6ffd73, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d68edc6a040f, unit_d79bc5f7d0bd, unit_e96060603661, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_75aea2ee24:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_c as unit_d68edc6a040f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_8 as unit_e96060603661
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_75aea2ee24 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "clone", False, True)
        local_t2p_l29_4c5d1997b2_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "liveRun", False, True)
        local_t2p_l30_f4b3324412_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "originalRun", False, True)
        local_t2p_l31_c45a39a612_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "wrapped", False, True)
        local_t2p_l32_adacdc6612_12 = value_12
        value_14 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec
        value_14 = value_14._value if not value_14._state else value_14.get()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_14, "isRecursiveSchema", "isRecursiveSchema", True)
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_17 = local_t2p_l27_bbe1d21ecf_3
        value_18 = _Cell(value_17)
        value_19 = _Vector([value_18], 1)
        local_t2p_l33_2273933e52_19 = _Cell(value_19)
        value_21 = local_t2p_l33_2273933e52_19
        value_22 = value_21
        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_15, value_16, value_22, "isRecursiveSchema", True, True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23, True)
        if value_24:
            value_25 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb
            value_25 = value_25._value if not value_25._state else value_25.get()
            value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_25, "ZodCompileUnsupportedError", True)
            value_27 = "a schema whose subtree contains a reference cycle"
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
            value_29 = _Cell(value_28)
            value_30 = _Vector([value_29], 1)
            local_t2p_l34_ff37ecc8ca_30 = _Cell(value_30)
            value_32 = local_t2p_l34_ff37ecc8ca_30
            value_33 = value_32
            value_34 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_26, value_33, True)
            raise _Thrown("_exception_e18b50ad06c684", value_34, True)
        else:
            pass
        value_35 = local_t2p_l29_4c5d1997b2_6
        value_36 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_36 = value_36._value if not value_36._state else value_36.get()
        value_37 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_36, True)
        local_t2p_l35_b2aa569bbd_37 = value_37
        value_39 = local_t2p_l35_b2aa569bbd_37
        value_40 = "clone"
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
        value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_39, value_41, True)
        local_t2p_l36_817f2a98e4_42 = value_42
        value_44 = local_t2p_l35_b2aa569bbd_37
        value_45 = local_t2p_l36_817f2a98e4_42
        value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_44, value_45, True)
        local_t2p_l37_91a9f6584d_46 = value_46
        value_48 = local_t2p_l37_91a9f6584d_46
        value_49 = local_t2p_l35_b2aa569bbd_37
        value_50 = local_t2p_l36_817f2a98e4_42
        value_51 = local_t2p_l27_bbe1d21ecf_3
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l38_1ba6fabe56_53 = _Cell(value_53)
        value_55 = local_t2p_l38_1ba6fabe56_53
        value_56 = value_55
        value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_48, value_49, value_50, value_56, True)
        value_58 = value_57
        value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_58, True)
        value_60 = local_t2p_l30_f4b3324412_8
        value_61 = local_t2p_l27_bbe1d21ecf_3
        value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_61, "_zod", True)
        value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_62, "run", True)
        value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_60, value_63, True)
        value_65 = local_t2p_l31_c45a39a612_10
        value_66 = local_t2p_l30_f4b3324412_8
        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66, True)
        value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_67, "__originalRun", True)
        local_t2p_l39_f5e4bdac94_68 = value_68
        value_70 = local_t2p_l39_f5e4bdac94_68
        value_71 = value_70.tag
        value_72 = value_71 == 0
        value_73 = value_72
        if not value_72:
            value_74 = local_t2p_l39_f5e4bdac94_68
            value_75 = value_74.tag
            value_76 = value_75 == 1
            value_73 = value_76
        if value_73:
            value_78 = local_t2p_l30_f4b3324412_8
            value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78, True)
            value_77 = value_79
        else:
            value_80 = local_t2p_l39_f5e4bdac94_68
            value_77 = value_80
        value_81 = value_77
        value_82 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_65, value_81, True)
        value_83 = local_t2p_l32_adacdc6612_12
        value_84 = local_t2p_l28_fa5f01525c_4
        value_85 = _Cell(value_84)
        value_86 = local_t2p_l31_c45a39a612_10
        value_87 = _Cell(value_86)
        def value_88(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_0ad52b97e6(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_89 = capture0._value if not capture0._state else capture0.get()
                value_90 = _storage._copy_e18b50ad06c684(value_89, True)
                value_91 = _Cell(value_90)
                value_92 = capture1._value if not capture1._state else capture1.get()
                value_93 = _Cell(value_92)
                return value_88(value_91, value_93)
            return _Function(unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_0ad52b97e6, invoke, clone, state._function_code(unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_0ad52b97e6), (state, capture0, capture1,))
        value_94 = value_88(value_85, value_87)
        value_95 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "wrapped", 2.0, "(payload, ctx) => {\n        if (ctx?.async ||\n            ctx?.direction === \"backward\" ||\n            ctx?.skipChecks ||\n            ctx?.[FALLBACK_FLAG]) {\n            return originalRun(payload, ctx);\n        }\n        // A memoized back-edge: only the runtime can close a reference cycle, and a transform on one must raise $ZodCyclicError from its own parse.\n        if (ctx && isBackEdge(ctx, payload.value)) {\n            return originalRun(payload, ctx);\n        }\n        const out = parser(payload.value);\n        if (out !== INVALID) {\n            payload.value = out;\n            return payload;\n        }\n        // Mark this parse as runtime-driven: under global mode every nested schema carries its own compiled wrapper, and without the flag the parent's runtime fallback re-enters each child's fast path, running user callbacks a third time on invalid input.\n        if (ctx)\n            ctx[FALLBACK_FLAG] = true;\n        return originalRun(payload, ctx);\n    }", False, True, value_94, True)
        value_96 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_83, value_95, True)
        value_97 = local_t2p_l32_adacdc6612_12
        value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97, True)
        local_t2p_l40_8779ef86a9_98 = value_98
        value_100 = "__originalRun"
        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
        local_t2p_l41_2e65edf862_101 = value_101
        value_103 = local_t2p_l31_c45a39a612_10
        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103, True)
        local_t2p_l42_cf6373f4d7_104 = value_104
        value_106 = local_t2p_l40_8779ef86a9_98
        value_107 = local_t2p_l41_2e65edf862_101
        value_108 = local_t2p_l42_cf6373f4d7_104
        value_109 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_106, value_107, value_108, True, True)
        value_110 = local_t2p_l42_cf6373f4d7_104
        value_111 = value_110
        value_112 = value_111
        value_113 = local_t2p_l29_4c5d1997b2_6
        value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113, True)
        value_115 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_114, "_zod", True)
        value_116 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_115, "bag", True)
        local_t2p_l43_afdf41e8b9_116 = value_116
        value_118 = "fallbackRun"
        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
        local_t2p_l44_98e87f3811_119 = value_119
        value_121 = local_t2p_l31_c45a39a612_10
        value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121, True)
        local_t2p_l45_43479e4ff3_122 = value_122
        value_124 = local_t2p_l43_afdf41e8b9_116
        value_125 = local_t2p_l44_98e87f3811_119
        value_126 = local_t2p_l45_43479e4ff3_122
        value_127 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_124, value_125, value_126, True, True)
        value_128 = local_t2p_l45_43479e4ff3_122
        value_129 = value_128
        value_130 = value_129
        value_131 = local_t2p_l29_4c5d1997b2_6
        value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_131, True)
        value_133 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_132, "_zod", True)
        value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_133, "bag", True)
        local_t2p_l46_1d7e83e9bb_134 = value_134
        value_136 = "validator"
        value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_136,))
        local_t2p_l47_e24738c294_137 = value_137
        value_139 = local_t2p_l28_fa5f01525c_4
        local_t2p_l48_6e13c3f6c3_139 = value_139
        value_141 = local_t2p_l46_1d7e83e9bb_134
        value_142 = local_t2p_l47_e24738c294_137
        value_143 = local_t2p_l48_6e13c3f6c3_139
        value_144 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_141, value_142, value_143, True, True)
        value_145 = local_t2p_l48_6e13c3f6c3_139
        value_146 = value_145
        value_147 = value_146
        value_148 = local_t2p_l29_4c5d1997b2_6
        value_149 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_148, True)
        value_150 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_149, "_zod", True)
        local_t2p_l49_dfa465f779_150 = value_150
        value_152 = "run"
        value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_152,))
        local_t2p_l50_a93244f920_153 = value_153
        value_155 = local_t2p_l32_adacdc6612_12
        value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155, True)
        local_t2p_l51_495981ac44_156 = value_156
        value_158 = local_t2p_l49_dfa465f779_150
        value_159 = local_t2p_l50_a93244f920_153
        value_160 = local_t2p_l51_495981ac44_156
        value_161 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_158, value_159, value_160, True, True)
        value_162 = local_t2p_l51_495981ac44_156
        value_163 = value_162
        value_164 = value_163
        value_165 = local_t2p_l30_f4b3324412_8
        value_166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_165, True)
        value_167 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_166, "__originalRun", True)
        value_168 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_167, True)
        value_169 = not (value_168)
        value_170 = value_169
        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_170,))
        value_172 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_171, True)
        if value_172:
            def value_173():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_3a7388fdbc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_173()
                return _Function(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_3a7388fdbc, invoke, clone, state._function_code(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_3a7388fdbc), (state, ))
            value_174 = value_173()
            value_175 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:7092", "installCompiledUserMethods", 3.0, "function installCompiledUserMethods(target, source, parser) {\n    const targetAny = target;\n    const sourceAny = source;\n    if (typeof sourceAny.safeParse === \"function\") {\n        const originalSafeParse = sourceAny.safeParse;\n        targetAny.safeParse = (data, params) => {\n            const out = parser(data);\n            if (out !== INVALID) {\n                return { success: true, data: out };\n            }\n            return originalSafeParse(data, params);\n        };\n    }\n    if (typeof sourceAny.parse === \"function\") {\n        const originalParse = sourceAny.parse;\n        targetAny.parse = (data, params) => {\n            const out = parser(data);\n            if (out !== INVALID) {\n                return out;\n            }\n            return originalParse(data, params);\n        };\n    }\n}", True, True, value_174, True)
            value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_177 = local_t2p_l29_4c5d1997b2_6
            value_178 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_177, True)
            value_179 = _Cell(value_178)
            value_180 = local_t2p_l27_bbe1d21ecf_3
            value_181 = _Cell(value_180)
            value_182 = local_t2p_l28_fa5f01525c_4
            value_183 = _Cell(value_182)
            value_184 = _Vector([value_179, value_181, value_183], 3)
            local_t2p_l52_4223434bf1_184 = _Cell(value_184)
            value_186 = local_t2p_l52_4223434bf1_184
            value_187 = value_186
            value_188 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_175, value_176, value_187, "installCompiledUserMethods", True, True)
        else:
            pass
        value_189 = local_t2p_l29_4c5d1997b2_6
        value_190 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_189, True)
        raise _Return(value_190)
        value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_191)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f26e38a011 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f26e38a011(state, local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1, local_t2p_l133_93c8fd8dd5_2, local_t2p_l134_a802cd0be7_3, local_t2p_l135_096085a258_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f26e38a011"
    if not _by_value:
        local_t2p_l134_a802cd0be7_3 = local_t2p_l134_a802cd0be7_3._value if not local_t2p_l134_a802cd0be7_3._state else local_t2p_l134_a802cd0be7_3.get()
        local_t2p_l135_096085a258_4 = local_t2p_l135_096085a258_4._value if not local_t2p_l135_096085a258_4._state else local_t2p_l135_096085a258_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f26e38a011, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f26e38a011:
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
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f26e38a011 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "name", False, True)
        local_t2p_l136_ae846fa7aa_6 = value_6
        value_8 = local_t2p_l134_a802cd0be7_3
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "constants", True)
        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_9, True)
        local_t2p_l137_81d478ef98_10 = value_10
        value_12 = local_t2p_l137_81d478ef98_10
        value_13 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_12, 0.0, True)
        local_t2p_l138_ca7e7b6362_13 = value_13
        value_15 = None
        try:
            try:
                while True:
                    value_17 = local_t2p_l138_ca7e7b6362_13
                    value_18 = value_17 >= 0.0
                    value_19 = value_18
                    if not value_19:
                        break
                    try:
                        def value_20():
                            nonlocal local_t2p_l134_a802cd0be7_3, local_t2p_l135_096085a258_4, local_t2p_l138_ca7e7b6362_13
                            value_21 = local_t2p_l137_81d478ef98_10
                            value_22 = local_t2p_l138_ca7e7b6362_13
                            value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_21, value_22, True)
                            value_24 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_23, True)
                            local_t2p_l139_5521bc3a57_24 = value_24
                            local_t2p_l140_e536a2cffc_25 = _Cell(None, False)
                            value_27 = None
                            try:
                                try:
                                    value_29 = local_t2p_l139_5521bc3a57_24
                                    value_30 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_29, 0.0, True)
                                    local_t2p_l140_e536a2cffc_25._value = value_30
                                    local_t2p_l140_e536a2cffc_25._state = 0
                                except _Thrown as value_28:
                                    if value_28.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l141_870182163f_30 = _Cell(value_28.value)
                                        value_32 = None
                                        try:
                                            try:
                                                def value_34():
                                                    nonlocal local_t2p_l134_a802cd0be7_3, local_t2p_l135_096085a258_4, local_t2p_l138_ca7e7b6362_13
                                                    value_35 = None
                                                    try:
                                                        try:
                                                            value_37 = local_t2p_l139_5521bc3a57_24
                                                            value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_37, True)
                                                        except _Thrown as value_36:
                                                            if value_36.type_key == "_exception_e18b50ad06c684":
                                                                local_t2p_l142_7614050236_38 = _Cell(value_36.value)
                                                            else:
                                                                raise
                                                    except BaseException as value_36:
                                                        value_35 = value_36
                                                    if not isinstance(value_35, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_35):
                                                                pass
                                                        except BaseException as value_36:
                                                            value_35 = value_36
                                                    if value_35 is not None:
                                                        raise value_35
                                                value_34()
                                            except _Thrown as value_33:
                                                if value_33.type_key == "_exception_e18b50ad06c684":
                                                    local_t2p_l143_6d81c35155_39 = _Cell(value_33.value)
                                                else:
                                                    raise
                                        except BaseException as value_33:
                                            value_32 = value_33
                                        if not isinstance(value_32, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_32):
                                                    pass
                                            except BaseException as value_33:
                                                value_32 = value_33
                                        if value_32 is not None:
                                            raise value_32
                                        value_41 = local_t2p_l141_870182163f_30._value if not local_t2p_l141_870182163f_30._state else local_t2p_l141_870182163f_30.get()
                                        raise _Thrown("_exception_e18b50ad06c684", value_41, True)
                                    else:
                                        raise
                            except BaseException as value_28:
                                value_27 = value_28
                            if not isinstance(value_27, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_27):
                                        pass
                                except BaseException as value_28:
                                    value_27 = value_28
                            if value_27 is not None:
                                raise value_27
                            value_42 = local_t2p_l140_e536a2cffc_25._value if not local_t2p_l140_e536a2cffc_25._state else local_t2p_l140_e536a2cffc_25.get()
                            value_43 = value_42
                            local_t2p_l144_afba9a0f90_43 = value_43
                            local_t2p_l145_0cd52f4c23_44 = _Cell(None, False)
                            value_46 = None
                            try:
                                try:
                                    value_48 = local_t2p_l139_5521bc3a57_24
                                    value_49 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_48, 1.0, True)
                                    local_t2p_l145_0cd52f4c23_44._value = value_49
                                    local_t2p_l145_0cd52f4c23_44._state = 0
                                except _Thrown as value_47:
                                    if value_47.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l146_e0c98ecf34_49 = _Cell(value_47.value)
                                        value_51 = None
                                        try:
                                            try:
                                                def value_53():
                                                    nonlocal local_t2p_l134_a802cd0be7_3, local_t2p_l135_096085a258_4, local_t2p_l138_ca7e7b6362_13
                                                    value_54 = None
                                                    try:
                                                        try:
                                                            value_56 = local_t2p_l139_5521bc3a57_24
                                                            value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_56, True)
                                                        except _Thrown as value_55:
                                                            if value_55.type_key == "_exception_e18b50ad06c684":
                                                                local_t2p_l147_f90dc91665_57 = _Cell(value_55.value)
                                                            else:
                                                                raise
                                                    except BaseException as value_55:
                                                        value_54 = value_55
                                                    if not isinstance(value_54, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_54):
                                                                pass
                                                        except BaseException as value_55:
                                                            value_54 = value_55
                                                    if value_54 is not None:
                                                        raise value_54
                                                value_53()
                                            except _Thrown as value_52:
                                                if value_52.type_key == "_exception_e18b50ad06c684":
                                                    local_t2p_l148_6d4368a803_58 = _Cell(value_52.value)
                                                else:
                                                    raise
                                        except BaseException as value_52:
                                            value_51 = value_52
                                        if not isinstance(value_51, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_51):
                                                    pass
                                            except BaseException as value_52:
                                                value_51 = value_52
                                        if value_51 is not None:
                                            raise value_51
                                        value_60 = local_t2p_l146_e0c98ecf34_49._value if not local_t2p_l146_e0c98ecf34_49._state else local_t2p_l146_e0c98ecf34_49.get()
                                        raise _Thrown("_exception_e18b50ad06c684", value_60, True)
                                    else:
                                        raise
                            except BaseException as value_47:
                                value_46 = value_47
                            if not isinstance(value_46, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_46):
                                        pass
                                except BaseException as value_47:
                                    value_46 = value_47
                            if value_46 is not None:
                                raise value_46
                            value_61 = local_t2p_l145_0cd52f4c23_44._value if not local_t2p_l145_0cd52f4c23_44._state else local_t2p_l145_0cd52f4c23_44.get()
                            value_62 = value_61
                            local_t2p_l149_a3697c3e83_62 = value_62
                            value_64 = local_t2p_l139_5521bc3a57_24
                            value_65 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_64, 2.0, True)
                            value_66 = local_t2p_l149_a3697c3e83_62
                            value_67 = local_t2p_l135_096085a258_4
                            value_68 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_66, value_67, True)
                            value_69 = value_68
                            value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_69,))
                            value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_70, True)
                            if value_71:
                                value_72 = local_t2p_l144_afba9a0f90_43
                                raise _Return(value_72)
                            else:
                                pass
                        value_20()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_73():
                            nonlocal local_t2p_l134_a802cd0be7_3, local_t2p_l135_096085a258_4, local_t2p_l138_ca7e7b6362_13
                            value_74 = local_t2p_l137_81d478ef98_10
                            value_75 = local_t2p_l138_ca7e7b6362_13
                            value_76 = value_75 + 1.0
                            value_77 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_74, value_76, True)
                            local_t2p_l138_ca7e7b6362_13 = value_77
                        value_73()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_16:
                if value_16.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l150_e87f8ce08f_77 = _Cell(value_16.value)
                    value_79 = None
                    try:
                        try:
                            def value_81():
                                nonlocal local_t2p_l134_a802cd0be7_3, local_t2p_l135_096085a258_4, local_t2p_l138_ca7e7b6362_13
                                value_82 = local_t2p_l137_81d478ef98_10
                                value_83 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_82, True)
                            value_81()
                        except _Thrown as value_80:
                            if value_80.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l151_9fc4f6207a_83 = _Cell(value_80.value)
                            else:
                                raise
                    except BaseException as value_80:
                        value_79 = value_80
                    if not isinstance(value_79, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_79):
                                pass
                        except BaseException as value_80:
                            value_79 = value_80
                    if value_79 is not None:
                        raise value_79
                    value_85 = local_t2p_l150_e87f8ce08f_77._value if not local_t2p_l150_e87f8ce08f_77._state else local_t2p_l150_e87f8ce08f_77.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_85, True)
                else:
                    raise
        except BaseException as value_16:
            value_15 = value_16
        if not isinstance(value_15, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_15):
                    value_86 = local_t2p_l137_81d478ef98_10
                    value_87 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_86, True)
            except BaseException as value_16:
                value_15 = value_16
        if value_15 is not None:
            raise value_15
        value_88 = local_t2p_l136_ae846fa7aa_6
        value_89 = "c"
        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
        value_91 = local_t2p_l134_a802cd0be7_3
        local_t2p_l152_3241db987f_91 = value_91
        value_93 = "constantCounter"
        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
        local_t2p_l153_32630c5be0_94 = value_94
        value_96 = local_t2p_l152_3241db987f_91
        value_97 = local_t2p_l153_32630c5be0_94
        value_98 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_96, value_97, True)
        value_99 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_98, True)
        local_t2p_l154_d6377fcd0c_99 = value_99
        value_101 = local_t2p_l154_d6377fcd0c_99
        value_102 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_101, 1.0, True)
        local_t2p_l155_a896252f35_102 = value_102
        value_104 = local_t2p_l152_3241db987f_91
        value_105 = local_t2p_l153_32630c5be0_94
        value_106 = local_t2p_l155_a896252f35_102
        value_107 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_104, value_105, value_106, True, True)
        value_108 = local_t2p_l154_d6377fcd0c_99
        value_109 = value_108
        value_110 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_109, True)
        value_111 = ""
        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
        value_113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_110, value_112, True)
        value_114 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_90, value_113, True)
        value_115 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_88, value_114, True)
        value_116 = local_t2p_l134_a802cd0be7_3
        value_117 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_116, "constants", True)
        local_t2p_l156_cfe87aebb9_117 = value_117
        value_119 = local_t2p_l156_cfe87aebb9_117
        value_120 = "set"
        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
        value_122 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_119, value_121, True)
        local_t2p_l157_50fb04dc1b_122 = value_122
        value_124 = local_t2p_l156_cfe87aebb9_117
        value_125 = local_t2p_l157_50fb04dc1b_122
        value_126 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_124, value_125, True)
        local_t2p_l158_d72a5b5a82_126 = value_126
        value_128 = local_t2p_l158_d72a5b5a82_126
        value_129 = local_t2p_l156_cfe87aebb9_117
        value_130 = local_t2p_l157_50fb04dc1b_122
        value_131 = local_t2p_l136_ae846fa7aa_6
        value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_131, True)
        value_133 = _Cell(value_132)
        value_134 = local_t2p_l135_096085a258_4
        value_135 = _Cell(value_134)
        value_136 = _Vector([value_133, value_135], 2)
        local_t2p_l159_6525af1b89_136 = _Cell(value_136)
        value_138 = local_t2p_l159_6525af1b89_136
        value_139 = value_138
        value_140 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_128, value_129, value_130, value_139, True)
        value_141 = value_140
        value_142 = local_t2p_l136_ae846fa7aa_6
        value_143 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_142, True)
        raise _Return(value_143)
        value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_144)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_44879b55c6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_44879b55c6(state, local_t2p_l931_ee078de018_0, local_t2p_l932_91bedf4b7a_1, local_t2p_l933_33669da8e1_2, local_t2p_l934_aad8be63d6_3, local_t2p_l935_a115a2bb49_4, local_t2p_l936_06c9f58fca_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_44879b55c6"
    if not _by_value:
        local_t2p_l934_aad8be63d6_3 = local_t2p_l934_aad8be63d6_3._value if not local_t2p_l934_aad8be63d6_3._state else local_t2p_l934_aad8be63d6_3.get()
        local_t2p_l935_a115a2bb49_4 = local_t2p_l935_a115a2bb49_4._value if not local_t2p_l935_a115a2bb49_4._state else local_t2p_l935_a115a2bb49_4.get()
        local_t2p_l936_06c9f58fca_5 = local_t2p_l936_06c9f58fca_5._value if not local_t2p_l936_06c9f58fca_5._state else local_t2p_l936_06c9f58fca_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_44879b55c6, unit_31073c9e2e5f, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_44879b55c6:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4 import types as unit_31073c9e2e5f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_44879b55c6 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l937_05a72c8605_7 = value_7
        value_9 = local_t2p_l934_aad8be63d6_3
        local_t2p_l938_4acf75f896_9 = value_9
        value_11 = local_t2p_l938_4acf75f896_9
        value_12 = "write"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l939_cbe7f05893_14 = value_14
        value_16 = local_t2p_l938_4acf75f896_9
        value_17 = local_t2p_l939_cbe7f05893_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l940_d44095e315_18 = value_18
        value_20 = local_t2p_l940_d44095e315_18
        value_21 = local_t2p_l938_4acf75f896_9
        value_22 = local_t2p_l939_cbe7f05893_14
        value_23 = "if (typeof "
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = local_t2p_l936_06c9f58fca_5
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_25, True)
        value_27 = " !== \"bigint\") return INVALID;"
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_26, value_28, True)
        value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_24, value_29, True)
        value_31 = _Cell(value_30)
        value_32 = _Vector([value_31], 1)
        local_t2p_l941_c4eb588b19_32 = _Cell(value_32)
        value_34 = local_t2p_l941_c4eb588b19_32
        value_35 = value_34
        value_36 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_35, True)
        value_37 = value_36
        value_38 = local_t2p_l937_05a72c8605_7
        value_39 = local_t2p_l935_a115a2bb49_4
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "_zod", True)
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_40, "def", True)
        value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_38, value_41, True)
        value_43 = local_t2p_l937_05a72c8605_7
        value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_43, True)
        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, "format", True)
        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_45, True)
        if value_46:
            value_47 = local_t2p_l937_05a72c8605_7
            value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47, True)
            value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_48, "format", True)
            local_t2p_l942_ac09700e8a_49 = value_49
            local_t2p_l943_4bfd2f2df0_50 = 2
            value_52 = None
            try:
                try:
                    def value_54():
                        nonlocal local_t2p_l934_aad8be63d6_3, local_t2p_l935_a115a2bb49_4, local_t2p_l936_06c9f58fca_5, local_t2p_l943_4bfd2f2df0_50
                        value_55 = local_t2p_l943_4bfd2f2df0_50
                        value_56 = value_55 == 2
                        value_57 = value_56
                        if value_56:
                            value_58 = local_t2p_l942_ac09700e8a_49
                            value_59 = "int64"
                            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
                            value_61 = _storage._equal_e18b50ad06c684(value_58, value_60)
                            value_57 = value_61
                        if value_57:
                            local_t2p_l943_4bfd2f2df0_50 = 0
                        else:
                            pass
                        value_62 = local_t2p_l943_4bfd2f2df0_50
                        value_63 = value_62 == 2
                        value_64 = value_63
                        if value_63:
                            value_65 = local_t2p_l942_ac09700e8a_49
                            value_66 = "uint64"
                            value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                            value_68 = _storage._equal_e18b50ad06c684(value_65, value_67)
                            value_64 = value_68
                        if value_64:
                            local_t2p_l943_4bfd2f2df0_50 = 1
                        else:
                            pass
                        value_69 = local_t2p_l943_4bfd2f2df0_50
                        value_70 = value_69 <= 0
                        if value_70:
                            value_71 = local_t2p_l934_aad8be63d6_3
                            local_t2p_l944_216d3a158f_71 = value_71
                            value_73 = local_t2p_l944_216d3a158f_71
                            value_74 = "write"
                            value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
                            value_76 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_73, value_75, True)
                            local_t2p_l945_8ae1cd3c16_76 = value_76
                            value_78 = local_t2p_l944_216d3a158f_71
                            value_79 = local_t2p_l945_8ae1cd3c16_76
                            value_80 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_78, value_79, True)
                            local_t2p_l946_98d75d0a2a_80 = value_80
                            value_82 = local_t2p_l946_98d75d0a2a_80
                            value_83 = local_t2p_l944_216d3a158f_71
                            value_84 = local_t2p_l945_8ae1cd3c16_76
                            value_85 = "if ("
                            value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                            value_87 = local_t2p_l936_06c9f58fca_5
                            value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_87, True)
                            value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_86, value_88, True)
                            value_90 = " < -9223372036854775808n || "
                            value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
                            value_92 = local_t2p_l936_06c9f58fca_5
                            value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_92, True)
                            value_94 = " > 9223372036854775807n) return INVALID;"
                            value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
                            value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_93, value_95, True)
                            value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_91, value_96, True)
                            value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_89, value_97, True)
                            value_99 = _Cell(value_98)
                            value_100 = _Vector([value_99], 1)
                            local_t2p_l947_dfaeb78d22_100 = _Cell(value_100)
                            value_102 = local_t2p_l947_dfaeb78d22_100
                            value_103 = value_102
                            value_104 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_82, value_83, value_84, value_103, True)
                            value_105 = value_104
                            value_106 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_653aeed2b2._empty_0
                            raise _Thrown("_exception_45c5d77ee01c96", value_106, True)
                        else:
                            pass
                        value_107 = local_t2p_l943_4bfd2f2df0_50
                        value_108 = value_107 <= 1
                        if value_108:
                            value_109 = local_t2p_l934_aad8be63d6_3
                            local_t2p_l948_6a49b6293e_109 = value_109
                            value_111 = local_t2p_l948_6a49b6293e_109
                            value_112 = "write"
                            value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
                            value_114 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_111, value_113, True)
                            local_t2p_l949_8b2ab5495f_114 = value_114
                            value_116 = local_t2p_l948_6a49b6293e_109
                            value_117 = local_t2p_l949_8b2ab5495f_114
                            value_118 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_116, value_117, True)
                            local_t2p_l950_7de07bd2bf_118 = value_118
                            value_120 = local_t2p_l950_7de07bd2bf_118
                            value_121 = local_t2p_l948_6a49b6293e_109
                            value_122 = local_t2p_l949_8b2ab5495f_114
                            value_123 = "if ("
                            value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_123,))
                            value_125 = local_t2p_l936_06c9f58fca_5
                            value_126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_125, True)
                            value_127 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_124, value_126, True)
                            value_128 = " < 0n || "
                            value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_128,))
                            value_130 = local_t2p_l936_06c9f58fca_5
                            value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_130, True)
                            value_132 = " > 18446744073709551615n) return INVALID;"
                            value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
                            value_134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_131, value_133, True)
                            value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_129, value_134, True)
                            value_136 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_127, value_135, True)
                            value_137 = _Cell(value_136)
                            value_138 = _Vector([value_137], 1)
                            local_t2p_l951_11288e5c97_138 = _Cell(value_138)
                            value_140 = local_t2p_l951_11288e5c97_138
                            value_141 = value_140
                            value_142 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_120, value_121, value_122, value_141, True)
                            value_143 = value_142
                            value_144 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_653aeed2b2._empty_0
                            raise _Thrown("_exception_45c5d77ee01c96", value_144, True)
                        else:
                            pass
                    value_54()
                except _Thrown as value_53:
                    if value_53.type_key == "_exception_45c5d77ee01c96":
                        local_t2p_l952_472874aa9d_144 = _Cell(value_53.value)
                    else:
                        raise
            except BaseException as value_53:
                value_52 = value_53
            if not isinstance(value_52, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_52):
                        pass
                except BaseException as value_53:
                    value_52 = value_53
            if value_52 is not None:
                raise value_52
        else:
            pass
        value_146 = local_t2p_l936_06c9f58fca_5
        raise _Return(value_146)
        value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_147)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_14cc7aec9a = False
def fn____npm_cache_packages_e149b34141797f1bdf_14cc7aec9a(state, local_t2p_l953_200146000a_0, local_t2p_l954_f29885f9c6_1, local_t2p_l955_ed4038ec66_2, local_t2p_l956_b36f784e82_3, local_t2p_l957_c869e195b8_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_14cc7aec9a"
    if not _by_value:
        local_t2p_l956_b36f784e82_3 = local_t2p_l956_b36f784e82_3._value if not local_t2p_l956_b36f784e82_3._state else local_t2p_l956_b36f784e82_3.get()
        local_t2p_l957_c869e195b8_4 = local_t2p_l957_c869e195b8_4._value if not local_t2p_l957_c869e195b8_4._state else local_t2p_l957_c869e195b8_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_14cc7aec9a, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_14cc7aec9a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_14cc7aec9a = True
    try:
        value_6 = local_t2p_l956_b36f784e82_3
        local_t2p_l958_98f1915cd5_6 = value_6
        value_8 = local_t2p_l958_98f1915cd5_6
        value_9 = "write"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l959_2bb5b029e5_11 = value_11
        value_13 = local_t2p_l958_98f1915cd5_6
        value_14 = local_t2p_l959_2bb5b029e5_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l960_822107ecc4_15 = value_15
        value_17 = local_t2p_l960_822107ecc4_15
        value_18 = local_t2p_l958_98f1915cd5_6
        value_19 = local_t2p_l959_2bb5b029e5_11
        value_20 = "if (typeof "
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = local_t2p_l957_c869e195b8_4
        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_22, True)
        value_24 = " !== \"symbol\") return INVALID;"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_23, value_25, True)
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_21, value_26, True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_28], 1)
        local_t2p_l961_2d46d8b4ae_29 = _Cell(value_29)
        value_31 = local_t2p_l961_2d46d8b4ae_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_32, True)
        value_34 = value_33
        value_35 = local_t2p_l957_c869e195b8_4
        return value_35
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_36
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cec20be3a3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cec20be3a3(state, local_t2p_l1385_7ba36f6e3a_0, local_t2p_l1386_3afbee3b07_1, local_t2p_l1387_105cce1737_2, local_t2p_l1388_4c3a0f93fa_3, local_t2p_l1389_9c7da1fcaa_4, local_t2p_l1390_68d6b882e2_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cec20be3a3"
    if not _by_value:
        local_t2p_l1388_4c3a0f93fa_3 = local_t2p_l1388_4c3a0f93fa_3._value if not local_t2p_l1388_4c3a0f93fa_3._state else local_t2p_l1388_4c3a0f93fa_3.get()
        local_t2p_l1389_9c7da1fcaa_4 = local_t2p_l1389_9c7da1fcaa_4._value if not local_t2p_l1389_9c7da1fcaa_4._state else local_t2p_l1389_9c7da1fcaa_4.get()
        local_t2p_l1390_68d6b882e2_5 = local_t2p_l1390_68d6b882e2_5._value if not local_t2p_l1390_68d6b882e2_5._state else local_t2p_l1390_68d6b882e2_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cec20be3a3, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_444b26dc5b65, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cec20be3a3:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_b as unit_444b26dc5b65
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cec20be3a3 = True
    try:
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_7, True)
        local_t2p_l1391_81777cf70c_8 = value_8
        value_10 = local_t2p_l1391_81777cf70c_8
        value_11 = "sizeCaps"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l1392_2607ed0ebc_13 = value_13
        value_15 = local_t2p_l1391_81777cf70c_8
        value_16 = local_t2p_l1392_2607ed0ebc_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l1393_f40d76a80a_17 = value_17
        value_19 = local_t2p_l1393_f40d76a80a_17
        value_20 = local_t2p_l1391_81777cf70c_8
        value_21 = local_t2p_l1392_2607ed0ebc_13
        value_22 = local_t2p_l1389_9c7da1fcaa_4
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "_zod", True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "def", True)
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "checks", True)
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_26], 1)
        local_t2p_l1394_5457be2611_27 = _Cell(value_27)
        value_29 = local_t2p_l1394_5457be2611_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_30, True)
        value_32 = value_31
        value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_32, True)
        local_t2p_l1395_1bd7a035ca_33 = value_33
        value_35 = local_t2p_l1395_1bd7a035ca_33
        value_36 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_35, 0.0, True)
        local_t2p_l1396_0bf571c5f2_36 = value_36
        value_38 = None
        try:
            try:
                while True:
                    value_40 = local_t2p_l1396_0bf571c5f2_36
                    value_41 = value_40 >= 0.0
                    value_42 = value_41
                    if not value_42:
                        break
                    try:
                        def value_43():
                            nonlocal local_t2p_l1388_4c3a0f93fa_3, local_t2p_l1389_9c7da1fcaa_4, local_t2p_l1390_68d6b882e2_5, local_t2p_l1396_0bf571c5f2_36
                            value_44 = local_t2p_l1395_1bd7a035ca_33
                            value_45 = local_t2p_l1396_0bf571c5f2_36
                            value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_44, value_45, True)
                            value_47 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_46, True)
                            local_t2p_l1397_5bbd5d7212_47 = value_47
                            local_t2p_l1398_3ea74f2555_48 = _Cell(None, False)
                            value_50 = None
                            try:
                                try:
                                    value_52 = local_t2p_l1397_5bbd5d7212_47
                                    value_53 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_52, 0.0, True)
                                    value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsToNumberChecked_133974__fc8aea5979(state, value_53, True)
                                    local_t2p_l1398_3ea74f2555_48._value = value_54
                                    local_t2p_l1398_3ea74f2555_48._state = 0
                                except _Thrown as value_51:
                                    if value_51.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l1399_366d1f1bdd_54 = _Cell(value_51.value)
                                        value_56 = None
                                        try:
                                            try:
                                                def value_58():
                                                    nonlocal local_t2p_l1388_4c3a0f93fa_3, local_t2p_l1389_9c7da1fcaa_4, local_t2p_l1390_68d6b882e2_5, local_t2p_l1396_0bf571c5f2_36
                                                    value_59 = None
                                                    try:
                                                        try:
                                                            value_61 = local_t2p_l1397_5bbd5d7212_47
                                                            value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_61, True)
                                                        except _Thrown as value_60:
                                                            if value_60.type_key == "_exception_e18b50ad06c684":
                                                                local_t2p_l1400_13202c67ed_62 = _Cell(value_60.value)
                                                            else:
                                                                raise
                                                    except BaseException as value_60:
                                                        value_59 = value_60
                                                    if not isinstance(value_59, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_59):
                                                                pass
                                                        except BaseException as value_60:
                                                            value_59 = value_60
                                                    if value_59 is not None:
                                                        raise value_59
                                                value_58()
                                            except _Thrown as value_57:
                                                if value_57.type_key == "_exception_e18b50ad06c684":
                                                    local_t2p_l1401_297f19986d_63 = _Cell(value_57.value)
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
                                        value_65 = local_t2p_l1399_366d1f1bdd_54._value if not local_t2p_l1399_366d1f1bdd_54._state else local_t2p_l1399_366d1f1bdd_54.get()
                                        raise _Thrown("_exception_e18b50ad06c684", value_65, True)
                                    else:
                                        raise
                            except BaseException as value_51:
                                value_50 = value_51
                            if not isinstance(value_50, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_50):
                                        pass
                                except BaseException as value_51:
                                    value_50 = value_51
                            if value_50 is not None:
                                raise value_50
                            value_66 = local_t2p_l1398_3ea74f2555_48._value if not local_t2p_l1398_3ea74f2555_48._state else local_t2p_l1398_3ea74f2555_48.get()
                            value_67 = value_66
                            local_t2p_l1402_bacab908d2_67 = value_67
                            local_t2p_l1403_a9d081a42f_68 = _Cell(None, False)
                            value_70 = None
                            try:
                                try:
                                    value_72 = local_t2p_l1397_5bbd5d7212_47
                                    value_73 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_72, 1.0, True)
                                    local_t2p_l1403_a9d081a42f_68._value = value_73
                                    local_t2p_l1403_a9d081a42f_68._state = 0
                                except _Thrown as value_71:
                                    if value_71.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l1404_188807efad_73 = _Cell(value_71.value)
                                        value_75 = None
                                        try:
                                            try:
                                                def value_77():
                                                    nonlocal local_t2p_l1388_4c3a0f93fa_3, local_t2p_l1389_9c7da1fcaa_4, local_t2p_l1390_68d6b882e2_5, local_t2p_l1396_0bf571c5f2_36, local_t2p_l1402_bacab908d2_67
                                                    value_78 = None
                                                    try:
                                                        try:
                                                            value_80 = local_t2p_l1397_5bbd5d7212_47
                                                            value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_80, True)
                                                        except _Thrown as value_79:
                                                            if value_79.type_key == "_exception_e18b50ad06c684":
                                                                local_t2p_l1405_b7bec9590d_81 = _Cell(value_79.value)
                                                            else:
                                                                raise
                                                    except BaseException as value_79:
                                                        value_78 = value_79
                                                    if not isinstance(value_78, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_78):
                                                                pass
                                                        except BaseException as value_79:
                                                            value_78 = value_79
                                                    if value_78 is not None:
                                                        raise value_78
                                                value_77()
                                            except _Thrown as value_76:
                                                if value_76.type_key == "_exception_e18b50ad06c684":
                                                    local_t2p_l1406_76b3f97177_82 = _Cell(value_76.value)
                                                else:
                                                    raise
                                        except BaseException as value_76:
                                            value_75 = value_76
                                        if not isinstance(value_75, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_75):
                                                    pass
                                            except BaseException as value_76:
                                                value_75 = value_76
                                        if value_75 is not None:
                                            raise value_75
                                        value_84 = local_t2p_l1404_188807efad_73._value if not local_t2p_l1404_188807efad_73._state else local_t2p_l1404_188807efad_73.get()
                                        raise _Thrown("_exception_e18b50ad06c684", value_84, True)
                                    else:
                                        raise
                            except BaseException as value_71:
                                value_70 = value_71
                            if not isinstance(value_70, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_70):
                                        pass
                                except BaseException as value_71:
                                    value_70 = value_71
                            if value_70 is not None:
                                raise value_70
                            value_85 = local_t2p_l1403_a9d081a42f_68._value if not local_t2p_l1403_a9d081a42f_68._state else local_t2p_l1403_a9d081a42f_68.get()
                            value_86 = value_85
                            local_t2p_l1407_8ae3dcc2cb_86 = value_86
                            value_88 = local_t2p_l1397_5bbd5d7212_47
                            value_89 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_88, 2.0, True)
                            value_90 = local_t2p_l1388_4c3a0f93fa_3
                            local_t2p_l1408_9f7670c680_90 = value_90
                            value_92 = local_t2p_l1408_9f7670c680_90
                            value_93 = "write"
                            value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                            value_95 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_92, value_94, True)
                            local_t2p_l1409_8ad94046d1_95 = value_95
                            value_97 = local_t2p_l1408_9f7670c680_90
                            value_98 = local_t2p_l1409_8ad94046d1_95
                            value_99 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_97, value_98, True)
                            local_t2p_l1410_94bf5acd57_99 = value_99
                            value_101 = local_t2p_l1410_94bf5acd57_99
                            value_102 = local_t2p_l1408_9f7670c680_90
                            value_103 = local_t2p_l1409_8ad94046d1_95
                            value_104 = "if ("
                            value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                            value_106 = local_t2p_l1390_68d6b882e2_5
                            value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_106, True)
                            value_108 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_105, value_107, True)
                            value_109 = " > "
                            value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_109,))
                            def value_111():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_36ccff0656(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_111()
                                return _Function(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_36ccff0656, invoke, clone, state._function_code(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_36ccff0656), (state, ))
                            value_112 = value_111()
                            value_113 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:18392", "numericOperand", 2.0, "function numericOperand(value, label) {\n    if (typeof value !== \"number\" || !Number.isFinite(value)) {\n        throw new ZodCompileUnsupportedError(`${label} bound of type ${typeof value}`);\n    }\n    return `${value}`;\n}", True, True, value_112, True)
                            value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_115 = local_t2p_l1402_bacab908d2_67
                            value_116 = value_115
                            value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_116,))
                            value_118 = _Cell(value_117)
                            value_119 = local_t2p_l1407_8ae3dcc2cb_86
                            value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_119, "_zod", True)
                            value_121 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_120, "def", True)
                            value_122 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_121, "check", True)
                            value_123 = _Cell(value_122)
                            value_124 = _Vector([value_118, value_123], 2)
                            local_t2p_l1411_4909ad9f3c_124 = _Cell(value_124)
                            value_126 = local_t2p_l1411_4909ad9f3c_124
                            value_127 = value_126
                            value_128 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_113, value_114, value_127, "numericOperand", True, True)
                            value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_128, True)
                            value_130 = ") return INVALID;"
                            value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_130,))
                            value_132 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_129, value_131, True)
                            value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_110, value_132, True)
                            value_134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_108, value_133, True)
                            value_135 = _Cell(value_134)
                            value_136 = _Vector([value_135], 1)
                            local_t2p_l1412_ae748a23bd_136 = _Cell(value_136)
                            value_138 = local_t2p_l1412_ae748a23bd_136
                            value_139 = value_138
                            value_140 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_101, value_102, value_103, value_139, True)
                            value_141 = value_140
                        value_43()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_142():
                            nonlocal local_t2p_l1388_4c3a0f93fa_3, local_t2p_l1389_9c7da1fcaa_4, local_t2p_l1390_68d6b882e2_5, local_t2p_l1396_0bf571c5f2_36
                            value_143 = local_t2p_l1395_1bd7a035ca_33
                            value_144 = local_t2p_l1396_0bf571c5f2_36
                            value_145 = value_144 + 1.0
                            value_146 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_143, value_145, True)
                            local_t2p_l1396_0bf571c5f2_36 = value_146
                        value_142()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_39:
                if value_39.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1413_db7f8324f5_146 = _Cell(value_39.value)
                    value_148 = None
                    try:
                        try:
                            def value_150():
                                nonlocal local_t2p_l1388_4c3a0f93fa_3, local_t2p_l1389_9c7da1fcaa_4, local_t2p_l1390_68d6b882e2_5, local_t2p_l1396_0bf571c5f2_36
                                value_151 = local_t2p_l1395_1bd7a035ca_33
                                value_152 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_151, True)
                            value_150()
                        except _Thrown as value_149:
                            if value_149.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l1414_bb53569d08_152 = _Cell(value_149.value)
                            else:
                                raise
                    except BaseException as value_149:
                        value_148 = value_149
                    if not isinstance(value_148, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_148):
                                pass
                        except BaseException as value_149:
                            value_148 = value_149
                    if value_148 is not None:
                        raise value_148
                    value_154 = local_t2p_l1413_db7f8324f5_146._value if not local_t2p_l1413_db7f8324f5_146._state else local_t2p_l1413_db7f8324f5_146.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_154, True)
                else:
                    raise
        except BaseException as value_39:
            value_38 = value_39
        if not isinstance(value_38, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_38):
                    value_155 = local_t2p_l1395_1bd7a035ca_33
                    value_156 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_155, True)
            except BaseException as value_39:
                value_38 = value_39
        if value_38 is not None:
            raise value_38
        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_157)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e7f23f4975 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e7f23f4975(state, local_t2p_l1415_7f79b0c548_0, local_t2p_l1416_b1b9360b0e_1, local_t2p_l1417_99a0287a9e_2, local_t2p_l1418_902e7ed3e9_3, local_t2p_l1419_3bca362783_4, local_t2p_l1420_5cc24457d0_5, local_t2p_l1421_7a7f85c6ff_6, local_t2p_l1422_0c1ef68a4a_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e7f23f4975"
    if not _by_value:
        local_t2p_l1418_902e7ed3e9_3 = local_t2p_l1418_902e7ed3e9_3._value if not local_t2p_l1418_902e7ed3e9_3._state else local_t2p_l1418_902e7ed3e9_3.get()
        local_t2p_l1419_3bca362783_4 = local_t2p_l1419_3bca362783_4._value if not local_t2p_l1419_3bca362783_4._state else local_t2p_l1419_3bca362783_4.get()
        local_t2p_l1420_5cc24457d0_5 = local_t2p_l1420_5cc24457d0_5._value if not local_t2p_l1420_5cc24457d0_5._state else local_t2p_l1420_5cc24457d0_5.get()
        local_t2p_l1421_7a7f85c6ff_6 = local_t2p_l1421_7a7f85c6ff_6._value if not local_t2p_l1421_7a7f85c6ff_6._state else local_t2p_l1421_7a7f85c6ff_6.get()
        local_t2p_l1422_0c1ef68a4a_7 = local_t2p_l1422_0c1ef68a4a_7._value if not local_t2p_l1422_0c1ef68a4a_7._state else local_t2p_l1422_0c1ef68a4a_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7f23f4975, unit_51fda80c043a, unit_67ea2f6cc884, unit_73e301235121, unit_7b3fe7ddb961, unit_8fa2f7a08b7e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7f23f4975:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_9 as unit_8fa2f7a08b7e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7f23f4975 = True
    try:
        value_9 = local_t2p_l1422_0c1ef68a4a_7
        local_t2p_l1423_b61c97da51_9 = value_9
        value_11 = local_t2p_l1423_b61c97da51_9
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = _storage._equal_e18b50ad06c684(value_11, value_12)
        if value_13:
            value_15 = True
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
            value_14 = value_16
        else:
            value_17 = local_t2p_l1423_b61c97da51_9
            value_14 = value_17
        value_18 = value_14
        local_t2p_l1424_668479c746_18 = value_18
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l1425_1dcc05f7da_20 = value_20
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "outputVar", False, True)
        local_t2p_l1426_ff7fc8d328_22 = value_22
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "iVar", False, True)
        local_t2p_l1427_6d872f23b1_24 = value_24
        value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "elemVar", False, True)
        local_t2p_l1428_22cf8ad1d7_26 = value_26
        value_28 = local_t2p_l1425_1dcc05f7da_20
        value_29 = local_t2p_l1420_5cc24457d0_5
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "_zod", True)
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, "def", True)
        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_31, True)
        value_33 = local_t2p_l1418_902e7ed3e9_3
        local_t2p_l1429_2adeb15a29_33 = value_33
        value_35 = local_t2p_l1429_2adeb15a29_33
        value_36 = "write"
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
        value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_35, value_37, True)
        local_t2p_l1430_1111e09a5c_38 = value_38
        value_40 = local_t2p_l1429_2adeb15a29_33
        value_41 = local_t2p_l1430_1111e09a5c_38
        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_40, value_41, True)
        local_t2p_l1431_9c67c33386_42 = value_42
        value_44 = local_t2p_l1431_9c67c33386_42
        value_45 = local_t2p_l1429_2adeb15a29_33
        value_46 = local_t2p_l1430_1111e09a5c_38
        value_47 = "if (!Array.isArray("
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
        value_49 = local_t2p_l1421_7a7f85c6ff_6
        value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_49, True)
        value_51 = ")) return INVALID;"
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
        value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_50, value_52, True)
        value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_48, value_53, True)
        value_55 = _Cell(value_54)
        value_56 = _Vector([value_55], 1)
        local_t2p_l1432_f66f0d12da_56 = _Cell(value_56)
        value_58 = local_t2p_l1432_f66f0d12da_56
        value_59 = value_58
        value_60 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_44, value_45, value_46, value_59, True)
        value_61 = value_60
        def value_62():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_142463df74(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_62()
            return _Function(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_142463df74, invoke, clone, state._function_code(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_142463df74), (state, ))
        value_63 = value_62()
        value_64 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:57091", "generateSizeGate", 3.0, "function generateSizeGate(doc, schema, size) {\n    for (const [max, check] of util.sizeCaps(schema._zod.def.checks)) {\n        doc.write(`if (${size} > ${numericOperand(max, check._zod.def.check)}) return INVALID;`);\n    }\n}", True, True, value_63, True)
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_66 = local_t2p_l1418_902e7ed3e9_3
        value_67 = _Cell(value_66)
        value_68 = local_t2p_l1420_5cc24457d0_5
        value_69 = _Cell(value_68)
        value_70 = ""
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
        value_72 = local_t2p_l1421_7a7f85c6ff_6
        value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_72, True)
        value_74 = ".length"
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
        value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_73, value_75, True)
        value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_71, value_76, True)
        value_78 = _Cell(value_77)
        value_79 = _Vector([value_67, value_69, value_78], 3)
        local_t2p_l1433_0edc1c16a8_79 = _Cell(value_79)
        value_81 = local_t2p_l1433_0edc1c16a8_79
        value_82 = value_81
        value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_64, value_65, value_82, "generateSizeGate", True, True)
        value_84 = local_t2p_l1426_ff7fc8d328_22
        value_85 = local_t2p_l1424_668479c746_18
        value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_85, True)
        if value_86:
            def value_88():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_88()
                return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
            value_89 = value_88()
            value_90 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_89, True)
            value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_92 = local_t2p_l1419_3bca362783_4
            value_93 = _Cell(value_92)
            value_94 = _Vector([value_93], 1)
            local_t2p_l1434_1598aff987_94 = _Cell(value_94)
            value_96 = local_t2p_l1434_1598aff987_94
            value_97 = value_96
            value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_90, value_91, value_97, "newVar", True, True)
            value_87 = value_98
        else:
            value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_87 = value_99
        value_100 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_84, value_87, True)
        value_101 = local_t2p_l1427_6d872f23b1_24
        def value_102():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_102()
            return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
        value_103 = value_102()
        value_104 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_103, True)
        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_106 = local_t2p_l1419_3bca362783_4
        value_107 = _Cell(value_106)
        value_108 = _Vector([value_107], 1)
        local_t2p_l1435_bc94475ec9_108 = _Cell(value_108)
        value_110 = local_t2p_l1435_bc94475ec9_108
        value_111 = value_110
        value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_104, value_105, value_111, "newVar", True, True)
        value_113 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_101, value_112, True)
        value_114 = local_t2p_l1428_22cf8ad1d7_26
        def value_115():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_115()
            return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
        value_116 = value_115()
        value_117 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_116, True)
        value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_119 = local_t2p_l1419_3bca362783_4
        value_120 = _Cell(value_119)
        value_121 = _Vector([value_120], 1)
        local_t2p_l1436_130cf73c22_121 = _Cell(value_121)
        value_123 = local_t2p_l1436_130cf73c22_121
        value_124 = value_123
        value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_117, value_118, value_124, "newVar", True, True)
        value_126 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_114, value_125, True)
        value_127 = local_t2p_l1426_ff7fc8d328_22
        value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_127, True)
        value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_128, True)
        if value_129:
            value_130 = local_t2p_l1418_902e7ed3e9_3
            local_t2p_l1437_9a268fad33_130 = value_130
            value_132 = local_t2p_l1437_9a268fad33_130
            value_133 = "write"
            value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_133,))
            value_135 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_132, value_134, True)
            local_t2p_l1438_abc0c0ef06_135 = value_135
            value_137 = local_t2p_l1437_9a268fad33_130
            value_138 = local_t2p_l1438_abc0c0ef06_135
            value_139 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_137, value_138, True)
            local_t2p_l1439_1cd52adf1f_139 = value_139
            value_141 = local_t2p_l1439_1cd52adf1f_139
            value_142 = local_t2p_l1437_9a268fad33_130
            value_143 = local_t2p_l1438_abc0c0ef06_135
            value_144 = "const "
            value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_144,))
            value_146 = local_t2p_l1426_ff7fc8d328_22
            value_147 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_146, True)
            value_148 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_147, True)
            value_149 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_145, value_148, True)
            value_150 = " = new Array("
            value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_150,))
            value_152 = local_t2p_l1421_7a7f85c6ff_6
            value_153 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_152, True)
            value_154 = ".length);"
            value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_154,))
            value_156 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_153, value_155, True)
            value_157 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_151, value_156, True)
            value_158 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_149, value_157, True)
            value_159 = _Cell(value_158)
            value_160 = _Vector([value_159], 1)
            local_t2p_l1440_c582685831_160 = _Cell(value_160)
            value_162 = local_t2p_l1440_c582685831_160
            value_163 = value_162
            value_164 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_141, value_142, value_143, value_163, True)
            value_165 = value_164
        else:
            pass
        value_166 = local_t2p_l1418_902e7ed3e9_3
        local_t2p_l1441_1104785d51_166 = value_166
        value_168 = local_t2p_l1441_1104785d51_166
        value_169 = "write"
        value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_169,))
        value_171 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_168, value_170, True)
        local_t2p_l1442_929abd217e_171 = value_171
        value_173 = local_t2p_l1441_1104785d51_166
        value_174 = local_t2p_l1442_929abd217e_171
        value_175 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_173, value_174, True)
        local_t2p_l1443_15e02f24ea_175 = value_175
        value_177 = local_t2p_l1443_15e02f24ea_175
        value_178 = local_t2p_l1441_1104785d51_166
        value_179 = local_t2p_l1442_929abd217e_171
        value_180 = "for (let "
        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_180,))
        value_182 = local_t2p_l1427_6d872f23b1_24
        value_183 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_182, True)
        value_184 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_183, True)
        value_185 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_181, value_184, True)
        value_186 = " = 0; "
        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_186,))
        value_188 = local_t2p_l1427_6d872f23b1_24
        value_189 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_188, True)
        value_190 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_189, True)
        value_191 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_187, value_190, True)
        value_192 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_185, value_191, True)
        value_193 = " < "
        value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_193,))
        value_195 = local_t2p_l1421_7a7f85c6ff_6
        value_196 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_195, True)
        value_197 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_194, value_196, True)
        value_198 = ".length; "
        value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_198,))
        value_200 = local_t2p_l1427_6d872f23b1_24
        value_201 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_200, True)
        value_202 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_201, True)
        value_203 = "++) {"
        value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_203,))
        value_205 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_202, value_204, True)
        value_206 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_199, value_205, True)
        value_207 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_197, value_206, True)
        value_208 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_192, value_207, True)
        value_209 = _Cell(value_208)
        value_210 = _Vector([value_209], 1)
        local_t2p_l1444_54e75e0d24_210 = _Cell(value_210)
        value_212 = local_t2p_l1444_54e75e0d24_210
        value_213 = value_212
        value_214 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_177, value_178, value_179, value_213, True)
        value_215 = value_214
        value_216 = local_t2p_l1418_902e7ed3e9_3
        local_t2p_l1445_e3624a5e63_216 = value_216
        value_218 = local_t2p_l1445_e3624a5e63_216
        value_219 = "indented"
        value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_219,))
        value_221 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_218, value_220, True)
        local_t2p_l1446_00fdbe6111_221 = value_221
        value_223 = local_t2p_l1445_e3624a5e63_216
        value_224 = local_t2p_l1446_00fdbe6111_221
        value_225 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_223, value_224, True)
        local_t2p_l1447_d40dc0db3a_225 = value_225
        value_227 = local_t2p_l1447_d40dc0db3a_225
        value_228 = local_t2p_l1445_e3624a5e63_216
        value_229 = local_t2p_l1446_00fdbe6111_221
        value_230 = local_t2p_l1419_3bca362783_4
        value_231 = _Cell(value_230)
        value_232 = local_t2p_l1421_7a7f85c6ff_6
        value_233 = _Cell(value_232)
        value_234 = local_t2p_l1424_668479c746_18
        value_235 = _Cell(value_234)
        value_236 = local_t2p_l1425_1dcc05f7da_20
        value_237 = _Cell(value_236)
        value_238 = local_t2p_l1426_ff7fc8d328_22
        value_239 = _Cell(value_238)
        value_240 = local_t2p_l1427_6d872f23b1_24
        value_241 = _Cell(value_240)
        value_242 = local_t2p_l1428_22cf8ad1d7_26
        value_243 = _Cell(value_242)
        def value_244(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
            def invoke(argument7, argument8, argument9, argument10):
                return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_86d41ef2ef(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7), _Cell(argument8), _Cell(argument9), _Cell(argument10))
            def clone():
                value_245 = capture0._value if not capture0._state else capture0.get()
                value_246 = _storage._copy_e18b50ad06c684(value_245, True)
                value_247 = _Cell(value_246)
                value_248 = capture1._value if not capture1._state else capture1.get()
                value_249 = _storage._copy_e18b50ad06c684(value_248, True)
                value_250 = _Cell(value_249)
                value_251 = capture2._value if not capture2._state else capture2.get()
                value_252 = _storage._copy_e18b50ad06c684(value_251, True)
                value_253 = _Cell(value_252)
                value_254 = capture3._value if not capture3._state else capture3.get()
                value_255 = _Cell(value_254)
                value_256 = capture4._value if not capture4._state else capture4.get()
                value_257 = _Cell(value_256)
                value_258 = capture5._value if not capture5._state else capture5.get()
                value_259 = _Cell(value_258)
                value_260 = capture6._value if not capture6._state else capture6.get()
                value_261 = _Cell(value_260)
                return value_244(value_247, value_250, value_253, value_255, value_257, value_259, value_261)
            return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_86d41ef2ef, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_86d41ef2ef), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
        value_262 = value_244(value_231, value_233, value_235, value_237, value_239, value_241, value_243)
        value_263 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(d) => {\n        d.write(`const ${elemVar} = ${accessor}[${iVar}];`);\n        const elemOutput = compileChild(d, ctx, def.element, elemVar, buildsValue);\n        if (outputVar && elemOutput !== null)\n            d.write(`${outputVar}[${iVar}] = ${elemOutput};`);\n    }", False, True, value_262, True)
        value_264 = _Cell(value_263)
        value_265 = _Vector([value_264], 1)
        local_t2p_l1448_57f6fbc394_265 = _Cell(value_265)
        value_267 = local_t2p_l1448_57f6fbc394_265
        value_268 = value_267
        value_269 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_227, value_228, value_229, value_268, True)
        value_270 = value_269
        value_271 = local_t2p_l1418_902e7ed3e9_3
        local_t2p_l1449_bccc8241d6_271 = value_271
        value_273 = local_t2p_l1449_bccc8241d6_271
        value_274 = "write"
        value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_274,))
        value_276 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_273, value_275, True)
        local_t2p_l1450_b5967a632e_276 = value_276
        value_278 = local_t2p_l1449_bccc8241d6_271
        value_279 = local_t2p_l1450_b5967a632e_276
        value_280 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_278, value_279, True)
        local_t2p_l1451_1d76c18c75_280 = value_280
        value_282 = local_t2p_l1451_1d76c18c75_280
        value_283 = local_t2p_l1449_bccc8241d6_271
        value_284 = local_t2p_l1450_b5967a632e_276
        value_285 = "}"
        value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_285,))
        value_287 = _Cell(value_286)
        value_288 = _Vector([value_287], 1)
        local_t2p_l1452_e5cf3b933a_288 = _Cell(value_288)
        value_290 = local_t2p_l1452_e5cf3b933a_288
        value_291 = value_290
        value_292 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_282, value_283, value_284, value_291, True)
        value_293 = value_292
        value_294 = local_t2p_l1426_ff7fc8d328_22
        value_295 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_294, True)
        return value_295
        value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_296
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d00d9d65a7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d00d9d65a7(state, local_t2p_l1627_840b758a66_0, local_t2p_l1628_92e2eb1007_1, local_t2p_l1629_225115dc4e_2, local_t2p_l1630_53c0918757_3, local_t2p_l1631_2c12d76c13_4, local_t2p_l1632_02766829db_5, local_t2p_l1633_6d1d37446e_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d00d9d65a7"
    if not _by_value:
        local_t2p_l1630_53c0918757_3 = local_t2p_l1630_53c0918757_3._value if not local_t2p_l1630_53c0918757_3._state else local_t2p_l1630_53c0918757_3.get()
        local_t2p_l1631_2c12d76c13_4 = local_t2p_l1631_2c12d76c13_4._value if not local_t2p_l1631_2c12d76c13_4._state else local_t2p_l1631_2c12d76c13_4.get()
        local_t2p_l1632_02766829db_5 = local_t2p_l1632_02766829db_5._value if not local_t2p_l1632_02766829db_5._state else local_t2p_l1632_02766829db_5.get()
        local_t2p_l1633_6d1d37446e_6 = local_t2p_l1633_6d1d37446e_6._value if not local_t2p_l1633_6d1d37446e_6._state else local_t2p_l1633_6d1d37446e_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d00d9d65a7, unit_00ad6fb9aff2, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_8fa2f7a08b7e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_d8c8de904049, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d00d9d65a7:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_f as unit_00ad6fb9aff2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_9 as unit_8fa2f7a08b7e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d00d9d65a7 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l1634_7cf79ce4ca_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "items", False, True)
        local_t2p_l1635_2082b84d04_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "rest", False, True)
        local_t2p_l1636_4c9d6a5726_12 = value_12
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "optinStart", False, True)
        local_t2p_l1637_e0c92e45a2_14 = value_14
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "optoutStart", False, True)
        local_t2p_l1638_d4f7f28a68_16 = value_16
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "outputVar", False, True)
        local_t2p_l1639_87f990c5d2_18 = value_18
        value_20 = local_t2p_l1634_7cf79ce4ca_8
        value_21 = local_t2p_l1632_02766829db_5
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "_zod", True)
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "def", True)
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_23, True)
        value_25 = local_t2p_l1635_2082b84d04_10
        value_26 = local_t2p_l1634_7cf79ce4ca_8
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26, True)
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "items", True)
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_25, value_28, True)
        value_30 = local_t2p_l1636_4c9d6a5726_12
        value_31 = local_t2p_l1634_7cf79ce4ca_8
        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31, True)
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "rest", True)
        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_30, value_33, True)
        value_35 = local_t2p_l1630_53c0918757_3
        local_t2p_l1640_8725a5edfe_35 = value_35
        value_37 = local_t2p_l1640_8725a5edfe_35
        value_38 = "write"
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
        value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_37, value_39, True)
        local_t2p_l1641_809b853bb8_40 = value_40
        value_42 = local_t2p_l1640_8725a5edfe_35
        value_43 = local_t2p_l1641_809b853bb8_40
        value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_42, value_43, True)
        local_t2p_l1642_fac0e2f49c_44 = value_44
        value_46 = local_t2p_l1642_fac0e2f49c_44
        value_47 = local_t2p_l1640_8725a5edfe_35
        value_48 = local_t2p_l1641_809b853bb8_40
        value_49 = "if (!Array.isArray("
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
        value_51 = local_t2p_l1633_6d1d37446e_6
        value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_51, True)
        value_53 = ")) return INVALID;"
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
        value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_52, value_54, True)
        value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_50, value_55, True)
        value_57 = _Cell(value_56)
        value_58 = _Vector([value_57], 1)
        local_t2p_l1643_d4ad2a95d2_58 = _Cell(value_58)
        value_60 = local_t2p_l1643_d4ad2a95d2_58
        value_61 = value_60
        value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_46, value_47, value_48, value_61, True)
        value_63 = value_62
        value_64 = local_t2p_l1637_e0c92e45a2_14
        def value_65():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_3cc0930ab8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_65()
            return _Function(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_3cc0930ab8, invoke, clone, state._function_code(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_3cc0930ab8), (state, ))
        value_66 = value_65()
        value_67 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:67571", "getTupleOptStart", 2.0, "function getTupleOptStart(items, key) {\n    for (let i = items.length - 1; i >= 0; i--) {\n        // Mirrors the runtime: optin is a three-rung ladder so any rung above `undefined` permits an absent slot; optout stays two-valued.\n        const omittable = key === \"optin\" ? items[i]._zod.optin !== undefined : items[i]._zod.optout === \"optional\";\n        if (!omittable)\n            return i + 1;\n    }\n    return 0;\n}", True, True, value_66, True)
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_69 = local_t2p_l1635_2082b84d04_10
        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69, True)
        value_71 = _Cell(value_70)
        value_72 = "optin"
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
        value_74 = _Cell(value_73)
        value_75 = _Vector([value_71, value_74], 2)
        local_t2p_l1644_911c238d9f_75 = _Cell(value_75)
        value_77 = local_t2p_l1644_911c238d9f_75
        value_78 = value_77
        value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_67, value_68, value_78, "getTupleOptStart", True, True)
        value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_64, value_79, True)
        value_81 = local_t2p_l1638_d4f7f28a68_16
        def value_82():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_3cc0930ab8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_82()
            return _Function(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_3cc0930ab8, invoke, clone, state._function_code(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_3cc0930ab8), (state, ))
        value_83 = value_82()
        value_84 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:67571", "getTupleOptStart", 2.0, "function getTupleOptStart(items, key) {\n    for (let i = items.length - 1; i >= 0; i--) {\n        // Mirrors the runtime: optin is a three-rung ladder so any rung above `undefined` permits an absent slot; optout stays two-valued.\n        const omittable = key === \"optin\" ? items[i]._zod.optin !== undefined : items[i]._zod.optout === \"optional\";\n        if (!omittable)\n            return i + 1;\n    }\n    return 0;\n}", True, True, value_83, True)
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_86 = local_t2p_l1635_2082b84d04_10
        value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86, True)
        value_88 = _Cell(value_87)
        value_89 = "optout"
        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
        value_91 = _Cell(value_90)
        value_92 = _Vector([value_88, value_91], 2)
        local_t2p_l1645_351ce8d156_92 = _Cell(value_92)
        value_94 = local_t2p_l1645_351ce8d156_92
        value_95 = value_94
        value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_84, value_85, value_95, "getTupleOptStart", True, True)
        value_97 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_81, value_96, True)
        value_98 = local_t2p_l1636_4c9d6a5726_12
        value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98, True)
        value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_99, True)
        if value_100:
            value_101 = local_t2p_l1630_53c0918757_3
            local_t2p_l1646_078e8ba391_101 = value_101
            value_103 = local_t2p_l1646_078e8ba391_101
            value_104 = "write"
            value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
            value_106 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_103, value_105, True)
            local_t2p_l1647_caa9f391ae_106 = value_106
            value_108 = local_t2p_l1646_078e8ba391_101
            value_109 = local_t2p_l1647_caa9f391ae_106
            value_110 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_108, value_109, True)
            local_t2p_l1648_8c5590b543_110 = value_110
            value_112 = local_t2p_l1648_8c5590b543_110
            value_113 = local_t2p_l1646_078e8ba391_101
            value_114 = local_t2p_l1647_caa9f391ae_106
            value_115 = "if ("
            value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
            value_117 = local_t2p_l1633_6d1d37446e_6
            value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_117, True)
            value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_116, value_118, True)
            value_120 = ".length < "
            value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
            value_122 = local_t2p_l1637_e0c92e45a2_14
            value_123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_122, True)
            value_124 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_123, True)
            value_125 = ") return INVALID;"
            value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_125,))
            value_127 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_124, value_126, True)
            value_128 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_121, value_127, True)
            value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_119, value_128, True)
            value_130 = _Cell(value_129)
            value_131 = _Vector([value_130], 1)
            local_t2p_l1649_35b3f8847f_131 = _Cell(value_131)
            value_133 = local_t2p_l1649_35b3f8847f_131
            value_134 = value_133
            value_135 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_112, value_113, value_114, value_134, True)
            value_136 = value_135
        else:
            value_137 = local_t2p_l1630_53c0918757_3
            local_t2p_l1650_2056037574_137 = value_137
            value_139 = local_t2p_l1650_2056037574_137
            value_140 = "write"
            value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_140,))
            value_142 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_139, value_141, True)
            local_t2p_l1651_c6cff4643a_142 = value_142
            value_144 = local_t2p_l1650_2056037574_137
            value_145 = local_t2p_l1651_c6cff4643a_142
            value_146 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_144, value_145, True)
            local_t2p_l1652_9702237bc9_146 = value_146
            value_148 = local_t2p_l1652_9702237bc9_146
            value_149 = local_t2p_l1650_2056037574_137
            value_150 = local_t2p_l1651_c6cff4643a_142
            value_151 = "if ("
            value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_151,))
            value_153 = local_t2p_l1633_6d1d37446e_6
            value_154 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_153, True)
            value_155 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_152, value_154, True)
            value_156 = ".length < "
            value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
            value_158 = local_t2p_l1637_e0c92e45a2_14
            value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158, True)
            value_160 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_159, True)
            value_161 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_157, value_160, True)
            value_162 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_155, value_161, True)
            value_163 = " || "
            value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_163,))
            value_165 = local_t2p_l1633_6d1d37446e_6
            value_166 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_165, True)
            value_167 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_164, value_166, True)
            value_168 = ".length > "
            value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_168,))
            value_170 = local_t2p_l1635_2082b84d04_10
            value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_170, True)
            value_172 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_171, "length", True)
            value_173 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_172, True)
            value_174 = ") return INVALID;"
            value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
            value_176 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_173, value_175, True)
            value_177 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_169, value_176, True)
            value_178 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_167, value_177, True)
            value_179 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_162, value_178, True)
            value_180 = _Cell(value_179)
            value_181 = _Vector([value_180], 1)
            local_t2p_l1653_8a65f493a7_181 = _Cell(value_181)
            value_183 = local_t2p_l1653_8a65f493a7_181
            value_184 = value_183
            value_185 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_148, value_149, value_150, value_184, True)
            value_186 = value_185
        value_187 = local_t2p_l1639_87f990c5d2_18
        def value_188():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_188()
            return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
        value_189 = value_188()
        value_190 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_189, True)
        value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_192 = local_t2p_l1631_2c12d76c13_4
        value_193 = _Cell(value_192)
        value_194 = _Vector([value_193], 1)
        local_t2p_l1654_2f434f69d8_194 = _Cell(value_194)
        value_196 = local_t2p_l1654_2f434f69d8_194
        value_197 = value_196
        value_198 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_190, value_191, value_197, "newVar", True, True)
        value_199 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_187, value_198, True)
        value_200 = local_t2p_l1630_53c0918757_3
        local_t2p_l1655_2e621b3027_200 = value_200
        value_202 = local_t2p_l1655_2e621b3027_200
        value_203 = "write"
        value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_203,))
        value_205 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_202, value_204, True)
        local_t2p_l1656_22616d5f26_205 = value_205
        value_207 = local_t2p_l1655_2e621b3027_200
        value_208 = local_t2p_l1656_22616d5f26_205
        value_209 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_207, value_208, True)
        local_t2p_l1657_176301b59b_209 = value_209
        value_211 = local_t2p_l1657_176301b59b_209
        value_212 = local_t2p_l1655_2e621b3027_200
        value_213 = local_t2p_l1656_22616d5f26_205
        value_214 = "const "
        value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_214,))
        value_216 = local_t2p_l1639_87f990c5d2_18
        value_217 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_216, True)
        value_218 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_217, True)
        value_219 = " = [];"
        value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_219,))
        value_221 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_218, value_220, True)
        value_222 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_215, value_221, True)
        value_223 = _Cell(value_222)
        value_224 = _Vector([value_223], 1)
        local_t2p_l1658_8720df9d88_224 = _Cell(value_224)
        value_226 = local_t2p_l1658_8720df9d88_224
        value_227 = value_226
        value_228 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_211, value_212, value_213, value_227, True)
        value_229 = value_228
        value_230 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", True, True)
        local_t2p_l1659_bbf23fe095_230 = _Cell(value_230)
        value_232 = local_t2p_l1659_bbf23fe095_230._value if not local_t2p_l1659_bbf23fe095_230._state else local_t2p_l1659_bbf23fe095_230.get()
        value_233 = 0.0
        value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_233,))
        value_235 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_232, value_234, True)
        value_236 = local_t2p_l1659_bbf23fe095_230._value if not local_t2p_l1659_bbf23fe095_230._state else local_t2p_l1659_bbf23fe095_230.get()
        value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_236, True)
        local_t2p_l1659_bbf23fe095_230._value = value_237
        local_t2p_l1659_bbf23fe095_230._state = 0
        while True:
            value_238 = local_t2p_l1659_bbf23fe095_230._value if not local_t2p_l1659_bbf23fe095_230._state else local_t2p_l1659_bbf23fe095_230.get()
            value_239 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_238, True)
            value_240 = local_t2p_l1635_2082b84d04_10
            value_241 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_240, True)
            value_242 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_241, "length", True)
            value_243 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_239, value_242, "Lt", True)
            value_244 = value_243
            value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_244,))
            value_246 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_245, True)
            value_247 = value_246
            if not value_247:
                break
            try:
                value_248 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "itemSchema", False, True)
                local_t2p_l1660_fd26f1426b_248 = value_248
                value_250 = local_t2p_l1660_fd26f1426b_248
                value_251 = local_t2p_l1635_2082b84d04_10
                value_252 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_251, True)
                value_253 = local_t2p_l1659_bbf23fe095_230._value if not local_t2p_l1659_bbf23fe095_230._state else local_t2p_l1659_bbf23fe095_230.get()
                value_254 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_253, True)
                value_255 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_252, value_254, True)
                value_256 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_250, value_255, True)
                value_257 = local_t2p_l1659_bbf23fe095_230._value if not local_t2p_l1659_bbf23fe095_230._state else local_t2p_l1659_bbf23fe095_230.get()
                value_258 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_257, True)
                value_259 = local_t2p_l1638_d4f7f28a68_16
                value_260 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_259, True)
                value_261 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_258, value_260, "Ge", True)
                value_262 = value_261
                value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_262,))
                value_264 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_263, True)
                if value_264:
                    value_265 = local_t2p_l1630_53c0918757_3
                    local_t2p_l1661_52dbb4c987_265 = value_265
                    value_267 = local_t2p_l1661_52dbb4c987_265
                    value_268 = "write"
                    value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_268,))
                    value_270 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_267, value_269, True)
                    local_t2p_l1662_2eeae88397_270 = value_270
                    value_272 = local_t2p_l1661_52dbb4c987_265
                    value_273 = local_t2p_l1662_2eeae88397_270
                    value_274 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_272, value_273, True)
                    local_t2p_l1663_6fcafa651f_274 = value_274
                    value_276 = local_t2p_l1663_6fcafa651f_274
                    value_277 = local_t2p_l1661_52dbb4c987_265
                    value_278 = local_t2p_l1662_2eeae88397_270
                    value_279 = "if ("
                    value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_279,))
                    value_281 = local_t2p_l1639_87f990c5d2_18
                    value_282 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_281, True)
                    value_283 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_282, True)
                    value_284 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_280, value_283, True)
                    value_285 = ".length === "
                    value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_285,))
                    value_287 = local_t2p_l1659_bbf23fe095_230._value if not local_t2p_l1659_bbf23fe095_230._state else local_t2p_l1659_bbf23fe095_230.get()
                    value_288 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_287, True)
                    value_289 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_288, True)
                    value_290 = ") {"
                    value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_290,))
                    value_292 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_289, value_291, True)
                    value_293 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_286, value_292, True)
                    value_294 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_284, value_293, True)
                    value_295 = _Cell(value_294)
                    value_296 = _Vector([value_295], 1)
                    local_t2p_l1664_c9faccc141_296 = _Cell(value_296)
                    value_298 = local_t2p_l1664_c9faccc141_296
                    value_299 = value_298
                    value_300 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_276, value_277, value_278, value_299, True)
                    value_301 = value_300
                    value_302 = local_t2p_l1630_53c0918757_3
                    local_t2p_l1665_b144d6a97b_302 = value_302
                    value_304 = local_t2p_l1665_b144d6a97b_302
                    value_305 = "indented"
                    value_306 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_305,))
                    value_307 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_304, value_306, True)
                    local_t2p_l1666_30135c028e_307 = value_307
                    value_309 = local_t2p_l1665_b144d6a97b_302
                    value_310 = local_t2p_l1666_30135c028e_307
                    value_311 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_309, value_310, True)
                    local_t2p_l1667_c06ade3d60_311 = value_311
                    value_313 = local_t2p_l1667_c06ade3d60_311
                    value_314 = local_t2p_l1665_b144d6a97b_302
                    value_315 = local_t2p_l1666_30135c028e_307
                    value_316 = local_t2p_l1631_2c12d76c13_4
                    value_317 = _Cell(value_316)
                    value_318 = local_t2p_l1633_6d1d37446e_6
                    value_319 = _Cell(value_318)
                    value_320 = local_t2p_l1639_87f990c5d2_18
                    value_321 = _Cell(value_320)
                    value_322 = local_t2p_l1659_bbf23fe095_230._value if not local_t2p_l1659_bbf23fe095_230._state else local_t2p_l1659_bbf23fe095_230.get()
                    value_323 = _Cell(value_322)
                    value_324 = local_t2p_l1660_fd26f1426b_248
                    value_325 = _Cell(value_324)
                    def value_326(capture0, capture1, capture2, capture3, capture4):
                        def invoke(argument5, argument6, argument7, argument8):
                            return fn____npm_cache_packages_e149b34141797f1bdf_af8060f1df(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                        def clone():
                            value_327 = capture0._value if not capture0._state else capture0.get()
                            value_328 = _storage._copy_e18b50ad06c684(value_327, True)
                            value_329 = _Cell(value_328)
                            value_330 = capture1._value if not capture1._state else capture1.get()
                            value_331 = _storage._copy_e18b50ad06c684(value_330, True)
                            value_332 = _Cell(value_331)
                            value_333 = capture2._value if not capture2._state else capture2.get()
                            value_334 = _Cell(value_333)
                            value_335 = capture3._value if not capture3._state else capture3.get()
                            value_336 = _Cell(value_335)
                            value_337 = capture4._value if not capture4._state else capture4.get()
                            value_338 = _Cell(value_337)
                            return value_326(value_329, value_332, value_334, value_336, value_338)
                        return _Function(fn____npm_cache_packages_e149b34141797f1bdf_af8060f1df, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_af8060f1df), (state, capture0, capture1, capture2, capture3, capture4,))
                    value_339 = value_326(value_317, value_319, value_321, value_323, value_325)
                    value_340 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(d) => {\n                d.write(`if (${i} < ${accessor}.length) {`);\n                d.indented((d2) => {\n                    const elemVar = newVar(ctx);\n                    d2.write(`const ${elemVar} = ${accessor}[${i}];`);\n                    const elemOutput = compileChild(d2, ctx, itemSchema, elemVar);\n                    d2.write(`${outputVar}[${i}] = ${elemOutput};`);\n                });\n                d.write(`} else {`);\n                d.indented((d2) => {\n                    // Middle rung: absence supplies nothing in its place, so truncate rather than running the item on `undefined` and keeping what it invents. Mirrors the leading gate in `handleTupleResults`.\n                    if (dropsWhenAbsent(itemSchema)) {\n                        d2.write(`${outputVar}.length = ${i};`);\n                        return;\n                    }\n                    const elemVar = newVar(ctx);\n                    const branchVar = newVar(ctx);\n                    d2.write(`const ${elemVar} = undefined;`);\n                    d2.write(`const ${branchVar} = (() => {`);\n                    d2.indented((d3) => {\n                        const elemOutput = compileChild(d3, ctx, itemSchema, elemVar);\n                        d3.write(`return ${elemOutput};`);\n                    });\n                    d2.write(`})();`);\n                    d2.write(`if (${branchVar} === INVALID || ${branchVar} === undefined) ${outputVar}.length = ${i};`);\n                    d2.write(`else ${outputVar}[${i}] = ${branchVar};`);\n                });\n                d.write(`}`);\n            }", False, True, value_339, True)
                    value_341 = _Cell(value_340)
                    value_342 = _Vector([value_341], 1)
                    local_t2p_l1668_37c393edcf_342 = _Cell(value_342)
                    value_344 = local_t2p_l1668_37c393edcf_342
                    value_345 = value_344
                    value_346 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_313, value_314, value_315, value_345, True)
                    value_347 = value_346
                    value_348 = local_t2p_l1630_53c0918757_3
                    local_t2p_l1669_9d7e7266e5_348 = value_348
                    value_350 = local_t2p_l1669_9d7e7266e5_348
                    value_351 = "write"
                    value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_351,))
                    value_353 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_350, value_352, True)
                    local_t2p_l1670_d1f716a6cc_353 = value_353
                    value_355 = local_t2p_l1669_9d7e7266e5_348
                    value_356 = local_t2p_l1670_d1f716a6cc_353
                    value_357 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_355, value_356, True)
                    local_t2p_l1671_6371ac42f6_357 = value_357
                    value_359 = local_t2p_l1671_6371ac42f6_357
                    value_360 = local_t2p_l1669_9d7e7266e5_348
                    value_361 = local_t2p_l1670_d1f716a6cc_353
                    value_362 = "}"
                    value_363 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_362,))
                    value_364 = _Cell(value_363)
                    value_365 = _Vector([value_364], 1)
                    local_t2p_l1672_81284dc594_365 = _Cell(value_365)
                    value_367 = local_t2p_l1672_81284dc594_365
                    value_368 = value_367
                    value_369 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_359, value_360, value_361, value_368, True)
                    value_370 = value_369
                else:
                    value_371 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "elemVar", False, True)
                    local_t2p_l1673_422f307572_371 = value_371
                    value_373 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "elemOutput", False, True)
                    local_t2p_l1674_9f13339adc_373 = value_373
                    value_375 = local_t2p_l1673_422f307572_371
                    def value_376():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_376()
                        return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                    value_377 = value_376()
                    value_378 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_377, True)
                    value_379 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_380 = local_t2p_l1631_2c12d76c13_4
                    value_381 = _Cell(value_380)
                    value_382 = _Vector([value_381], 1)
                    local_t2p_l1675_fb8b5f4f14_382 = _Cell(value_382)
                    value_384 = local_t2p_l1675_fb8b5f4f14_382
                    value_385 = value_384
                    value_386 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_378, value_379, value_385, "newVar", True, True)
                    value_387 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_375, value_386, True)
                    value_388 = local_t2p_l1630_53c0918757_3
                    local_t2p_l1676_cd24b91367_388 = value_388
                    value_390 = local_t2p_l1676_cd24b91367_388
                    value_391 = "write"
                    value_392 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_391,))
                    value_393 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_390, value_392, True)
                    local_t2p_l1677_ab66f141b7_393 = value_393
                    value_395 = local_t2p_l1676_cd24b91367_388
                    value_396 = local_t2p_l1677_ab66f141b7_393
                    value_397 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_395, value_396, True)
                    local_t2p_l1678_c6eacc41ab_397 = value_397
                    value_399 = local_t2p_l1678_c6eacc41ab_397
                    value_400 = local_t2p_l1676_cd24b91367_388
                    value_401 = local_t2p_l1677_ab66f141b7_393
                    value_402 = "const "
                    value_403 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_402,))
                    value_404 = local_t2p_l1673_422f307572_371
                    value_405 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_404, True)
                    value_406 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_405, True)
                    value_407 = " = "
                    value_408 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_407,))
                    value_409 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_406, value_408, True)
                    value_410 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_403, value_409, True)
                    value_411 = local_t2p_l1633_6d1d37446e_6
                    value_412 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_411, True)
                    value_413 = "["
                    value_414 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_413,))
                    value_415 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_412, value_414, True)
                    value_416 = local_t2p_l1659_bbf23fe095_230._value if not local_t2p_l1659_bbf23fe095_230._state else local_t2p_l1659_bbf23fe095_230.get()
                    value_417 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_416, True)
                    value_418 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_417, True)
                    value_419 = "];"
                    value_420 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_419,))
                    value_421 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_418, value_420, True)
                    value_422 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_415, value_421, True)
                    value_423 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_410, value_422, True)
                    value_424 = _Cell(value_423)
                    value_425 = _Vector([value_424], 1)
                    local_t2p_l1679_46fe852cfd_425 = _Cell(value_425)
                    value_427 = local_t2p_l1679_46fe852cfd_425
                    value_428 = value_427
                    value_429 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_399, value_400, value_401, value_428, True)
                    value_430 = value_429
                    value_431 = local_t2p_l1674_9f13339adc_373
                    def value_432():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_432()
                        return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396), (state, ))
                    value_433 = value_432()
                    value_434 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:11456", "compileChild", 4.0, "function compileChild(doc, ctx, schema, accessor, needsValue = true) {\n    const contentLen = doc.content.length;\n    const constantCount = ctx.constants.size;\n    const constantCounter = ctx.constantCounter;\n    const varCounter = ctx.varCounter;\n    try {\n        return generateCheck(doc, ctx, schema, accessor, needsValue);\n    }\n    catch (err) {\n        if (!(err instanceof ZodCompileUnsupportedError) || !err.islandable)\n            throw err;\n        doc.content.length = contentLen;\n        if (ctx.constants.size > constantCount) {\n            const trailing = Array.from(ctx.constants.keys()).slice(constantCount);\n            for (const k of trailing)\n                ctx.constants.delete(k);\n        }\n        ctx.constantCounter = constantCounter;\n        ctx.varCounter = varCounter;\n        return emitRuntimeIsland(doc, ctx, schema, accessor);\n    }\n}", True, True, value_433, True)
                    value_435 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_436 = local_t2p_l1630_53c0918757_3
                    value_437 = _Cell(value_436)
                    value_438 = local_t2p_l1631_2c12d76c13_4
                    value_439 = _Cell(value_438)
                    value_440 = local_t2p_l1660_fd26f1426b_248
                    value_441 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_440, True)
                    value_442 = _Cell(value_441)
                    value_443 = local_t2p_l1673_422f307572_371
                    value_444 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_443, True)
                    value_445 = _Cell(value_444)
                    value_446 = _Vector([value_437, value_439, value_442, value_445], 4)
                    local_t2p_l1680_abe991f14e_446 = _Cell(value_446)
                    value_448 = local_t2p_l1680_abe991f14e_446
                    value_449 = value_448
                    value_450 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_434, value_435, value_449, "compileChild", True, True)
                    value_451 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_431, value_450, True)
                    value_452 = local_t2p_l1630_53c0918757_3
                    local_t2p_l1681_d4ba3146b3_452 = value_452
                    value_454 = local_t2p_l1681_d4ba3146b3_452
                    value_455 = "write"
                    value_456 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_455,))
                    value_457 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_454, value_456, True)
                    local_t2p_l1682_9317f877b3_457 = value_457
                    value_459 = local_t2p_l1681_d4ba3146b3_452
                    value_460 = local_t2p_l1682_9317f877b3_457
                    value_461 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_459, value_460, True)
                    local_t2p_l1683_417405a233_461 = value_461
                    value_463 = local_t2p_l1683_417405a233_461
                    value_464 = local_t2p_l1681_d4ba3146b3_452
                    value_465 = local_t2p_l1682_9317f877b3_457
                    value_466 = ""
                    value_467 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_466,))
                    value_468 = local_t2p_l1639_87f990c5d2_18
                    value_469 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_468, True)
                    value_470 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_469, True)
                    value_471 = "["
                    value_472 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_471,))
                    value_473 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_470, value_472, True)
                    value_474 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_467, value_473, True)
                    value_475 = local_t2p_l1659_bbf23fe095_230._value if not local_t2p_l1659_bbf23fe095_230._state else local_t2p_l1659_bbf23fe095_230.get()
                    value_476 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_475, True)
                    value_477 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_476, True)
                    value_478 = "] = "
                    value_479 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_478,))
                    value_480 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_477, value_479, True)
                    value_481 = local_t2p_l1674_9f13339adc_373
                    value_482 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_481, True)
                    value_483 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_482, True)
                    value_484 = ";"
                    value_485 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_484,))
                    value_486 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_483, value_485, True)
                    value_487 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_480, value_486, True)
                    value_488 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_474, value_487, True)
                    value_489 = _Cell(value_488)
                    value_490 = _Vector([value_489], 1)
                    local_t2p_l1684_164d789558_490 = _Cell(value_490)
                    value_492 = local_t2p_l1684_164d789558_490
                    value_493 = value_492
                    value_494 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_463, value_464, value_465, value_493, True)
                    value_495 = value_494
            except _Continue:
                pass
            except _Break:
                break
            try:
                value_496 = local_t2p_l1659_bbf23fe095_230._value if not local_t2p_l1659_bbf23fe095_230._state else local_t2p_l1659_bbf23fe095_230.get()
                value_497 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_496, True)
                local_t2p_l1659_bbf23fe095_230._value = value_497
                local_t2p_l1659_bbf23fe095_230._state = 0
                value_498 = local_t2p_l1659_bbf23fe095_230._value if not local_t2p_l1659_bbf23fe095_230._state else local_t2p_l1659_bbf23fe095_230.get()
                value_499 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_498, "i", True)
                value_500 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_499, True)
                local_t2p_l1685_791d5f4095_500 = value_500
                value_502 = local_t2p_l1685_791d5f4095_500
                value_503 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_502, 1.0, True)
                local_t2p_l1686_fc54688f4c_503 = value_503
                value_505 = local_t2p_l1659_bbf23fe095_230._value if not local_t2p_l1659_bbf23fe095_230._state else local_t2p_l1659_bbf23fe095_230.get()
                value_506 = local_t2p_l1686_fc54688f4c_503
                value_507 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_505, value_506, True)
                value_508 = local_t2p_l1685_791d5f4095_500
                value_509 = value_508
            except _Continue:
                continue
            except _Break:
                break
        value_510 = local_t2p_l1636_4c9d6a5726_12
        value_511 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_510, True)
        value_512 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_511, True)
        if value_512:
            value_513 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "iVar", False, True)
            local_t2p_l1687_333aa36c35_513 = value_513
            value_515 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "elemVar", False, True)
            local_t2p_l1688_0a5879c86c_515 = value_515
            value_517 = local_t2p_l1687_333aa36c35_513
            def value_518():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_518()
                return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
            value_519 = value_518()
            value_520 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_519, True)
            value_521 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_522 = local_t2p_l1631_2c12d76c13_4
            value_523 = _Cell(value_522)
            value_524 = _Vector([value_523], 1)
            local_t2p_l1689_c3f853fbdd_524 = _Cell(value_524)
            value_526 = local_t2p_l1689_c3f853fbdd_524
            value_527 = value_526
            value_528 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_520, value_521, value_527, "newVar", True, True)
            value_529 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_517, value_528, True)
            value_530 = local_t2p_l1688_0a5879c86c_515
            def value_531():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_531()
                return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
            value_532 = value_531()
            value_533 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_532, True)
            value_534 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_535 = local_t2p_l1631_2c12d76c13_4
            value_536 = _Cell(value_535)
            value_537 = _Vector([value_536], 1)
            local_t2p_l1690_235914cbbd_537 = _Cell(value_537)
            value_539 = local_t2p_l1690_235914cbbd_537
            value_540 = value_539
            value_541 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_533, value_534, value_540, "newVar", True, True)
            value_542 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_530, value_541, True)
            value_543 = local_t2p_l1630_53c0918757_3
            local_t2p_l1691_5103abea50_543 = value_543
            value_545 = local_t2p_l1691_5103abea50_543
            value_546 = "write"
            value_547 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_546,))
            value_548 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_545, value_547, True)
            local_t2p_l1692_eda90cdc6e_548 = value_548
            value_550 = local_t2p_l1691_5103abea50_543
            value_551 = local_t2p_l1692_eda90cdc6e_548
            value_552 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_550, value_551, True)
            local_t2p_l1693_155f42afa1_552 = value_552
            value_554 = local_t2p_l1693_155f42afa1_552
            value_555 = local_t2p_l1691_5103abea50_543
            value_556 = local_t2p_l1692_eda90cdc6e_548
            value_557 = "for (let "
            value_558 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_557,))
            value_559 = local_t2p_l1687_333aa36c35_513
            value_560 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_559, True)
            value_561 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_560, True)
            value_562 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_558, value_561, True)
            value_563 = " = "
            value_564 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_563,))
            value_565 = local_t2p_l1635_2082b84d04_10
            value_566 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_565, True)
            value_567 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_566, "length", True)
            value_568 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_567, True)
            value_569 = "; "
            value_570 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_569,))
            value_571 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_568, value_570, True)
            value_572 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_564, value_571, True)
            value_573 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_562, value_572, True)
            value_574 = local_t2p_l1687_333aa36c35_513
            value_575 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_574, True)
            value_576 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_575, True)
            value_577 = " < "
            value_578 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_577,))
            value_579 = local_t2p_l1633_6d1d37446e_6
            value_580 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_579, True)
            value_581 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_578, value_580, True)
            value_582 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_576, value_581, True)
            value_583 = ".length; "
            value_584 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_583,))
            value_585 = local_t2p_l1687_333aa36c35_513
            value_586 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_585, True)
            value_587 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_586, True)
            value_588 = "++) {"
            value_589 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_588,))
            value_590 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_587, value_589, True)
            value_591 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_584, value_590, True)
            value_592 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_582, value_591, True)
            value_593 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_573, value_592, True)
            value_594 = _Cell(value_593)
            value_595 = _Vector([value_594], 1)
            local_t2p_l1694_652d4f0a7a_595 = _Cell(value_595)
            value_597 = local_t2p_l1694_652d4f0a7a_595
            value_598 = value_597
            value_599 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_554, value_555, value_556, value_598, True)
            value_600 = value_599
            value_601 = local_t2p_l1630_53c0918757_3
            local_t2p_l1695_0aae7a2891_601 = value_601
            value_603 = local_t2p_l1695_0aae7a2891_601
            value_604 = "indented"
            value_605 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_604,))
            value_606 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_603, value_605, True)
            local_t2p_l1696_7c082f9cd6_606 = value_606
            value_608 = local_t2p_l1695_0aae7a2891_601
            value_609 = local_t2p_l1696_7c082f9cd6_606
            value_610 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_608, value_609, True)
            local_t2p_l1697_c311290fba_610 = value_610
            value_612 = local_t2p_l1697_c311290fba_610
            value_613 = local_t2p_l1695_0aae7a2891_601
            value_614 = local_t2p_l1696_7c082f9cd6_606
            value_615 = local_t2p_l1631_2c12d76c13_4
            value_616 = _Cell(value_615)
            value_617 = local_t2p_l1633_6d1d37446e_6
            value_618 = _Cell(value_617)
            value_619 = local_t2p_l1636_4c9d6a5726_12
            value_620 = _Cell(value_619)
            value_621 = local_t2p_l1639_87f990c5d2_18
            value_622 = _Cell(value_621)
            value_623 = local_t2p_l1687_333aa36c35_513
            value_624 = _Cell(value_623)
            value_625 = local_t2p_l1688_0a5879c86c_515
            value_626 = _Cell(value_625)
            def value_627(capture0, capture1, capture2, capture3, capture4, capture5):
                def invoke(argument6, argument7, argument8, argument9):
                    return unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_38754bd3a2(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8), _Cell(argument9))
                def clone():
                    value_628 = capture0._value if not capture0._state else capture0.get()
                    value_629 = _storage._copy_e18b50ad06c684(value_628, True)
                    value_630 = _Cell(value_629)
                    value_631 = capture1._value if not capture1._state else capture1.get()
                    value_632 = _storage._copy_e18b50ad06c684(value_631, True)
                    value_633 = _Cell(value_632)
                    value_634 = capture2._value if not capture2._state else capture2.get()
                    value_635 = _Cell(value_634)
                    value_636 = capture3._value if not capture3._state else capture3.get()
                    value_637 = _Cell(value_636)
                    value_638 = capture4._value if not capture4._state else capture4.get()
                    value_639 = _Cell(value_638)
                    value_640 = capture5._value if not capture5._state else capture5.get()
                    value_641 = _Cell(value_640)
                    return value_627(value_630, value_633, value_635, value_637, value_639, value_641)
                return _Function(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_38754bd3a2, invoke, clone, state._function_code(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_38754bd3a2), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
            value_642 = value_627(value_616, value_618, value_620, value_622, value_624, value_626)
            value_643 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(d) => {\n            d.write(`const ${elemVar} = ${accessor}[${iVar}];`);\n            const elemOutput = compileChild(d, ctx, rest, elemVar);\n            d.write(`${outputVar}[${iVar}] = ${elemOutput};`);\n        }", False, True, value_642, True)
            value_644 = _Cell(value_643)
            value_645 = _Vector([value_644], 1)
            local_t2p_l1698_874b103f2b_645 = _Cell(value_645)
            value_647 = local_t2p_l1698_874b103f2b_645
            value_648 = value_647
            value_649 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_612, value_613, value_614, value_648, True)
            value_650 = value_649
            value_651 = local_t2p_l1630_53c0918757_3
            local_t2p_l1699_9ba02651eb_651 = value_651
            value_653 = local_t2p_l1699_9ba02651eb_651
            value_654 = "write"
            value_655 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_654,))
            value_656 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_653, value_655, True)
            local_t2p_l1700_2c73da1af7_656 = value_656
            value_658 = local_t2p_l1699_9ba02651eb_651
            value_659 = local_t2p_l1700_2c73da1af7_656
            value_660 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_658, value_659, True)
            local_t2p_l1701_d334225e2d_660 = value_660
            value_662 = local_t2p_l1701_d334225e2d_660
            value_663 = local_t2p_l1699_9ba02651eb_651
            value_664 = local_t2p_l1700_2c73da1af7_656
            value_665 = "}"
            value_666 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_665,))
            value_667 = _Cell(value_666)
            value_668 = _Vector([value_667], 1)
            local_t2p_l1702_81478edeba_668 = _Cell(value_668)
            value_670 = local_t2p_l1702_81478edeba_668
            value_671 = value_670
            value_672 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_662, value_663, value_664, value_671, True)
            value_673 = value_672
        else:
            pass
        value_674 = local_t2p_l1639_87f990c5d2_18
        value_675 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_674, True)
        return value_675
        value_676 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_676
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_05f7d0acdc = False
def fn____npm_cache_packages_e149b34141797f1bdf_05f7d0acdc(state, local_t2p_l2376_82adad8ebe_0, local_t2p_l2377_fdca215500_1, local_t2p_l2378_e598130898_2, local_t2p_l2379_235b47e7fe_3, local_t2p_l2380_79e4731f5d_4, local_t2p_l2381_bec785af05_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_05f7d0acdc"
    if not _by_value:
        local_t2p_l2376_82adad8ebe_0 = local_t2p_l2376_82adad8ebe_0._value if not local_t2p_l2376_82adad8ebe_0._state else local_t2p_l2376_82adad8ebe_0.get()
        local_t2p_l2378_e598130898_2 = local_t2p_l2378_e598130898_2._value if not local_t2p_l2378_e598130898_2._state else local_t2p_l2378_e598130898_2.get()
        local_t2p_l2379_235b47e7fe_3 = local_t2p_l2379_235b47e7fe_3._value if not local_t2p_l2379_235b47e7fe_3._state else local_t2p_l2379_235b47e7fe_3.get()
        local_t2p_l2380_79e4731f5d_4 = local_t2p_l2380_79e4731f5d_4._value if not local_t2p_l2380_79e4731f5d_4._state else local_t2p_l2380_79e4731f5d_4.get()
        local_t2p_l2381_bec785af05_5 = local_t2p_l2381_bec785af05_5._value if not local_t2p_l2381_bec785af05_5._state else local_t2p_l2381_bec785af05_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_05f7d0acdc, unit_232313f05355, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_05f7d0acdc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_05f7d0acdc = True
    try:
        value_7 = local_t2p_l2380_79e4731f5d_4
        local_t2p_l2382_e4f1ef2514_7 = value_7
        value_9 = local_t2p_l2382_e4f1ef2514_7
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = _storage._equal_e18b50ad06c684(value_9, value_10)
        if value_11:
            value_13 = True
            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
            value_12 = value_14
        else:
            value_15 = local_t2p_l2382_e4f1ef2514_7
            value_12 = value_15
        value_16 = value_12
        local_t2p_l2383_20d39dd500_16 = value_16
        value_18 = local_t2p_l2378_e598130898_2
        value_19 = local_t2p_l2377_fdca215500_1._value if not local_t2p_l2377_fdca215500_1._state else local_t2p_l2377_fdca215500_1.get()
        value_20 = "z.compile does not support "
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = local_t2p_l2379_235b47e7fe_3
        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_22, True)
        value_24 = "; this schema must use the runtime parser"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_23, value_25, True)
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_21, value_26, True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_28], 1)
        local_t2p_l2384_b454300488_29 = _Cell(value_29)
        value_31 = local_t2p_l2384_b454300488_29
        value_32 = value_31
        value_33 = local_t2p_l2376_82adad8ebe_0
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_33, True)
        value_35 = local_t2p_l2381_bec785af05_5
        value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsSuperConstructValueAt_9_3e86d2dade(state, value_18, value_19, value_32, value_34, value_35, True)
        local_t2p_l2377_fdca215500_1._value = value_36
        local_t2p_l2377_fdca215500_1._state = 0
        value_37 = local_t2p_l2377_fdca215500_1._value if not local_t2p_l2377_fdca215500_1._state else local_t2p_l2377_fdca215500_1.get()
        local_t2p_l2385_29702a686e_37 = value_37
        value_39 = "name"
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
        local_t2p_l2386_da0dc383be_40 = value_40
        value_42 = "ZodCompileUnsupportedError"
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
        local_t2p_l2387_6edb331aa4_43 = value_43
        value_45 = local_t2p_l2385_29702a686e_37
        value_46 = local_t2p_l2386_da0dc383be_40
        value_47 = local_t2p_l2387_6edb331aa4_43
        value_48 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_45, value_46, value_47, True, True)
        value_49 = local_t2p_l2387_6edb331aa4_43
        value_50 = value_49
        value_51 = value_50
        value_52 = local_t2p_l2377_fdca215500_1._value if not local_t2p_l2377_fdca215500_1._state else local_t2p_l2377_fdca215500_1.get()
        local_t2p_l2388_ad22449c8c_52 = value_52
        value_54 = "islandable"
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
        local_t2p_l2389_f3d10a2b0c_55 = value_55
        value_57 = local_t2p_l2383_20d39dd500_16
        local_t2p_l2390_aae3da418d_57 = value_57
        value_59 = local_t2p_l2388_ad22449c8c_52
        value_60 = local_t2p_l2389_f3d10a2b0c_55
        value_61 = local_t2p_l2390_aae3da418d_57
        value_62 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_59, value_60, value_61, True, True)
        value_63 = local_t2p_l2390_aae3da418d_57
        value_64 = value_63
        value_65 = value_64
        value_66 = local_t2p_l2377_fdca215500_1._value if not local_t2p_l2377_fdca215500_1._state else local_t2p_l2377_fdca215500_1.get()
        return value_66
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_973f78d226 = False
def fn____npm_cache_packages_e149b34141797f1bdf_973f78d226(state, local_t2p_l2628_bf5bed9e6d_0, local_t2p_l2629_622a57bfde_1, local_t2p_l2630_9eb1e8ccca_2, local_t2p_l2631_8bbb6d3601_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_973f78d226"
    if not _by_value:
        local_t2p_l2628_bf5bed9e6d_0 = local_t2p_l2628_bf5bed9e6d_0._value if not local_t2p_l2628_bf5bed9e6d_0._state else local_t2p_l2628_bf5bed9e6d_0.get()
        local_t2p_l2629_622a57bfde_1 = local_t2p_l2629_622a57bfde_1._value if not local_t2p_l2629_622a57bfde_1._state else local_t2p_l2629_622a57bfde_1.get()
        local_t2p_l2631_8bbb6d3601_3 = local_t2p_l2631_8bbb6d3601_3._value if not local_t2p_l2631_8bbb6d3601_3._state else local_t2p_l2631_8bbb6d3601_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_973f78d226, unit_51fda80c043a, unit_b0a1f694f5e0
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_973f78d226:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_973f78d226 = True
    try:
        value_5 = local_t2p_l2629_622a57bfde_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2631_8bbb6d3601_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2628_bf5bed9e6d_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2631_8bbb6d3601_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2631_8bbb6d3601_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2631_8bbb6d3601_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l2631_8bbb6d3601_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_d7850ecb7c(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e2ac4b6b12 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e2ac4b6b12(state, local_t2p_l2808_bf6e59b581_0, local_t2p_l2809_0debf99127_1, local_t2p_l2810_ed32808df7_2, local_t2p_l2811_8f06773cca_3, local_t2p_l2812_10c0989933_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e2ac4b6b12"
    if not _by_value:
        local_t2p_l2808_bf6e59b581_0 = local_t2p_l2808_bf6e59b581_0._value if not local_t2p_l2808_bf6e59b581_0._state else local_t2p_l2808_bf6e59b581_0.get()
        local_t2p_l2812_10c0989933_4 = local_t2p_l2812_10c0989933_4._value if not local_t2p_l2812_10c0989933_4._state else local_t2p_l2812_10c0989933_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2ac4b6b12, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2ac4b6b12:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2ac4b6b12 = True
    try:
        value_6 = local_t2p_l2812_10c0989933_4
        local_t2p_l2813_0e06b263a7_6 = value_6
        value_8 = local_t2p_l2813_0e06b263a7_6
        value_9 = "write"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l2814_3423e72b97_11 = value_11
        value_13 = local_t2p_l2813_0e06b263a7_6
        value_14 = local_t2p_l2814_3423e72b97_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l2815_762c15c3b1_15 = value_15
        value_17 = local_t2p_l2815_762c15c3b1_15
        value_18 = local_t2p_l2813_0e06b263a7_6
        value_19 = local_t2p_l2814_3423e72b97_11
        value_20 = "if ("
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = local_t2p_l2808_bf6e59b581_0
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
        value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_23, True)
        value_25 = ") return INVALID;"
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_24, value_26, True)
        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_21, value_27, True)
        value_29 = _Cell(value_28)
        value_30 = _Vector([value_29], 1)
        local_t2p_l2816_2b9d7cce37_30 = _Cell(value_30)
        value_32 = local_t2p_l2816_2b9d7cce37_30
        value_33 = value_32
        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_33, True)
        value_35 = value_34
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_36
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c8735e9c13 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c8735e9c13(state, local_t2p_l2822_87e959a3f5_0, local_t2p_l2823_0fa3890b04_1, local_t2p_l2824_d54d396d1b_2, local_t2p_l2825_7f01bf7a72_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c8735e9c13"
    if not _by_value:
        local_t2p_l2822_87e959a3f5_0 = local_t2p_l2822_87e959a3f5_0._value if not local_t2p_l2822_87e959a3f5_0._state else local_t2p_l2822_87e959a3f5_0.get()
        local_t2p_l2823_0fa3890b04_1 = local_t2p_l2823_0fa3890b04_1._value if not local_t2p_l2823_0fa3890b04_1._state else local_t2p_l2823_0fa3890b04_1.get()
        local_t2p_l2825_7f01bf7a72_3 = local_t2p_l2825_7f01bf7a72_3._value if not local_t2p_l2825_7f01bf7a72_3._state else local_t2p_l2825_7f01bf7a72_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c8735e9c13, unit_51fda80c043a, unit_b33c606c9e38
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c8735e9c13:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c8735e9c13 = True
    try:
        value_5 = local_t2p_l2823_0fa3890b04_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2825_7f01bf7a72_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2822_87e959a3f5_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2825_7f01bf7a72_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_0d7a01ac35(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2ba3898be1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2ba3898be1(state, local_t2p_l2843_3e13e3fdcc_0, local_t2p_l2844_52f5119ac8_1, local_t2p_l2845_44f7e27253_2, local_t2p_l2846_5d05969dbe_3, local_t2p_l2847_1a874daf27_4, local_t2p_l2848_528ff7f745_5, local_t2p_l2849_08d6962231_6, local_t2p_l2850_d0c9530586_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2ba3898be1"
    if not _by_value:
        local_t2p_l2843_3e13e3fdcc_0 = local_t2p_l2843_3e13e3fdcc_0._value if not local_t2p_l2843_3e13e3fdcc_0._state else local_t2p_l2843_3e13e3fdcc_0.get()
        local_t2p_l2844_52f5119ac8_1 = local_t2p_l2844_52f5119ac8_1._value if not local_t2p_l2844_52f5119ac8_1._state else local_t2p_l2844_52f5119ac8_1.get()
        local_t2p_l2845_44f7e27253_2 = local_t2p_l2845_44f7e27253_2._value if not local_t2p_l2845_44f7e27253_2._state else local_t2p_l2845_44f7e27253_2.get()
        local_t2p_l2846_5d05969dbe_3 = local_t2p_l2846_5d05969dbe_3._value if not local_t2p_l2846_5d05969dbe_3._state else local_t2p_l2846_5d05969dbe_3.get()
        local_t2p_l2850_d0c9530586_7 = local_t2p_l2850_d0c9530586_7._value if not local_t2p_l2850_d0c9530586_7._state else local_t2p_l2850_d0c9530586_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2ba3898be1, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_d8c8de904049, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2ba3898be1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2ba3898be1 = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "valVar", False, True)
        local_t2p_l2851_bdb525e834_9 = value_9
        value_11 = local_t2p_l2850_d0c9530586_7
        local_t2p_l2852_530140f03a_11 = value_11
        value_13 = local_t2p_l2852_530140f03a_11
        value_14 = "write"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_13, value_15, True)
        local_t2p_l2853_07ca7b0b3b_16 = value_16
        value_18 = local_t2p_l2852_530140f03a_11
        value_19 = local_t2p_l2853_07ca7b0b3b_16
        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_18, value_19, True)
        local_t2p_l2854_057b14c808_20 = value_20
        value_22 = local_t2p_l2854_057b14c808_20
        value_23 = local_t2p_l2852_530140f03a_11
        value_24 = local_t2p_l2853_07ca7b0b3b_16
        value_25 = "if (k === \"__proto__\") continue;"
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_27], 1)
        local_t2p_l2855_6f52219a3d_28 = _Cell(value_28)
        value_30 = local_t2p_l2855_6f52219a3d_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_22, value_23, value_24, value_31, True)
        value_33 = value_32
        value_34 = local_t2p_l2846_5d05969dbe_3
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_35, True)
        if value_36:
            value_37 = local_t2p_l2850_d0c9530586_7
            local_t2p_l2856_5d0ed34e59_37 = value_37
            value_39 = local_t2p_l2856_5d0ed34e59_37
            value_40 = "write"
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
            value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_39, value_41, True)
            local_t2p_l2857_f78e45654b_42 = value_42
            value_44 = local_t2p_l2856_5d0ed34e59_37
            value_45 = local_t2p_l2857_f78e45654b_42
            value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_44, value_45, True)
            local_t2p_l2858_a5ea0523f1_46 = value_46
            value_48 = local_t2p_l2858_a5ea0523f1_46
            value_49 = local_t2p_l2856_5d0ed34e59_37
            value_50 = local_t2p_l2857_f78e45654b_42
            value_51 = "if ("
            value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
            value_53 = local_t2p_l2846_5d05969dbe_3
            value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53, True)
            value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_54, True)
            value_56 = ".has(k)) continue;"
            value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
            value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_55, value_57, True)
            value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_52, value_58, True)
            value_60 = _Cell(value_59)
            value_61 = _Vector([value_60], 1)
            local_t2p_l2859_3c82ec4b61_61 = _Cell(value_61)
            value_63 = local_t2p_l2859_3c82ec4b61_61
            value_64 = value_63
            value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_48, value_49, value_50, value_64, True)
            value_66 = value_65
        else:
            pass
        value_67 = local_t2p_l2851_bdb525e834_9
        def value_68():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_68()
            return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
        value_69 = value_68()
        value_70 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_69, True)
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_72 = local_t2p_l2843_3e13e3fdcc_0
        value_73 = _Cell(value_72)
        value_74 = _Vector([value_73], 1)
        local_t2p_l2860_cccc1bde53_74 = _Cell(value_74)
        value_76 = local_t2p_l2860_cccc1bde53_74
        value_77 = value_76
        value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_70, value_71, value_77, "newVar", True, True)
        value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_67, value_78, True)
        value_80 = local_t2p_l2850_d0c9530586_7
        local_t2p_l2861_b70f6fbd49_80 = value_80
        value_82 = local_t2p_l2861_b70f6fbd49_80
        value_83 = "write"
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
        value_85 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_82, value_84, True)
        local_t2p_l2862_12b3516db0_85 = value_85
        value_87 = local_t2p_l2861_b70f6fbd49_80
        value_88 = local_t2p_l2862_12b3516db0_85
        value_89 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_87, value_88, True)
        local_t2p_l2863_f6417a77c1_89 = value_89
        value_91 = local_t2p_l2863_f6417a77c1_89
        value_92 = local_t2p_l2861_b70f6fbd49_80
        value_93 = local_t2p_l2862_12b3516db0_85
        value_94 = "const "
        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
        value_96 = local_t2p_l2851_bdb525e834_9
        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96, True)
        value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_97, True)
        value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_95, value_98, True)
        value_100 = " = "
        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
        value_102 = local_t2p_l2844_52f5119ac8_1
        value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_102, True)
        value_104 = "[k];"
        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
        value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_103, value_105, True)
        value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_101, value_106, True)
        value_108 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_99, value_107, True)
        value_109 = _Cell(value_108)
        value_110 = _Vector([value_109], 1)
        local_t2p_l2864_eb82e885b4_110 = _Cell(value_110)
        value_112 = local_t2p_l2864_eb82e885b4_110
        value_113 = value_112
        value_114 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_91, value_92, value_93, value_113, True)
        value_115 = value_114
        def value_116():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_116()
            return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396), (state, ))
        value_117 = value_116()
        value_118 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:11456", "compileChild", 4.0, "function compileChild(doc, ctx, schema, accessor, needsValue = true) {\n    const contentLen = doc.content.length;\n    const constantCount = ctx.constants.size;\n    const constantCounter = ctx.constantCounter;\n    const varCounter = ctx.varCounter;\n    try {\n        return generateCheck(doc, ctx, schema, accessor, needsValue);\n    }\n    catch (err) {\n        if (!(err instanceof ZodCompileUnsupportedError) || !err.islandable)\n            throw err;\n        doc.content.length = contentLen;\n        if (ctx.constants.size > constantCount) {\n            const trailing = Array.from(ctx.constants.keys()).slice(constantCount);\n            for (const k of trailing)\n                ctx.constants.delete(k);\n        }\n        ctx.constantCounter = constantCounter;\n        ctx.varCounter = varCounter;\n        return emitRuntimeIsland(doc, ctx, schema, accessor);\n    }\n}", True, True, value_117, True)
        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_120 = local_t2p_l2850_d0c9530586_7
        value_121 = _Cell(value_120)
        value_122 = local_t2p_l2843_3e13e3fdcc_0
        value_123 = _Cell(value_122)
        value_124 = local_t2p_l2845_44f7e27253_2
        value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_124, True)
        value_126 = _Cell(value_125)
        value_127 = local_t2p_l2851_bdb525e834_9
        value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_127, True)
        value_129 = _Cell(value_128)
        value_130 = False
        value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_130,))
        value_132 = _Cell(value_131)
        value_133 = _Vector([value_121, value_123, value_126, value_129, value_132], 5)
        local_t2p_l2865_2f44a2d4a9_133 = _Cell(value_133)
        value_135 = local_t2p_l2865_2f44a2d4a9_133
        value_136 = value_135
        value_137 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_118, value_119, value_136, "compileChild", True, True)
        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_138
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9341c4f3c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9341c4f3c3(state, local_t2p_l2885_8148a133b5_0, local_t2p_l2886_4d7394d300_1, local_t2p_l2887_2942209dab_2, local_t2p_l2888_dbea72fed7_3, local_t2p_l2889_9fbe72d862_4, local_t2p_l2890_a92042bd63_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9341c4f3c3"
    if not _by_value:
        local_t2p_l2885_8148a133b5_0 = local_t2p_l2885_8148a133b5_0._value if not local_t2p_l2885_8148a133b5_0._state else local_t2p_l2885_8148a133b5_0.get()
        local_t2p_l2886_4d7394d300_1 = local_t2p_l2886_4d7394d300_1._value if not local_t2p_l2886_4d7394d300_1._state else local_t2p_l2886_4d7394d300_1.get()
        local_t2p_l2887_2942209dab_2 = local_t2p_l2887_2942209dab_2._value if not local_t2p_l2887_2942209dab_2._state else local_t2p_l2887_2942209dab_2.get()
        local_t2p_l2888_dbea72fed7_3 = local_t2p_l2888_dbea72fed7_3._value if not local_t2p_l2888_dbea72fed7_3._state else local_t2p_l2888_dbea72fed7_3.get()
        local_t2p_l2890_a92042bd63_5 = local_t2p_l2890_a92042bd63_5._value if not local_t2p_l2890_a92042bd63_5._state else local_t2p_l2890_a92042bd63_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9341c4f3c3, unit_51fda80c043a, unit_e96060603661
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9341c4f3c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_8 as unit_e96060603661
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9341c4f3c3 = True
    try:
        value_7 = local_t2p_l2885_8148a133b5_0
        value_8 = local_t2p_l2886_4d7394d300_1
        value_9 = local_t2p_l2890_a92042bd63_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2887_2942209dab_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2888_dbea72fed7_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l2890_a92042bd63_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_4c1ee0d5a3(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0(state, local_t2p_l3040_8d4f556b85_0, local_t2p_l3041_22d1556d89_1, local_t2p_l3042_efd38612e3_2, local_t2p_l3043_9c24a53cc0_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0"
    if not _by_value:
        local_t2p_l3040_8d4f556b85_0 = local_t2p_l3040_8d4f556b85_0._value if not local_t2p_l3040_8d4f556b85_0._state else local_t2p_l3040_8d4f556b85_0.get()
        local_t2p_l3041_22d1556d89_1 = local_t2p_l3041_22d1556d89_1._value if not local_t2p_l3041_22d1556d89_1._state else local_t2p_l3041_22d1556d89_1.get()
        local_t2p_l3043_9c24a53cc0_3 = local_t2p_l3043_9c24a53cc0_3._value if not local_t2p_l3043_9c24a53cc0_3._state else local_t2p_l3043_9c24a53cc0_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0, unit_51fda80c043a, unit_f8e191a28db2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_3 as unit_f8e191a28db2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0 = True
    try:
        value_5 = local_t2p_l3041_22d1556d89_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l3043_9c24a53cc0_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3040_8d4f556b85_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l3043_9c24a53cc0_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_2a94e47f3a(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1a3b75edf7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1a3b75edf7(state, local_t2p_l3210_afda40da82_0, local_t2p_l3211_90eb69b7e1_1, local_t2p_l3212_dd6f0d125a_2, local_t2p_l3213_eb12f73439_3, local_t2p_l3214_48984233a4_4, local_t2p_l3215_10d0d0a9c3_5, local_t2p_l3216_bc47124302_6, local_t2p_l3217_77cf40e605_7, local_t2p_l3218_b80922c4e0_8, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1a3b75edf7"
    if not _by_value:
        local_t2p_l3210_afda40da82_0 = local_t2p_l3210_afda40da82_0._value if not local_t2p_l3210_afda40da82_0._state else local_t2p_l3210_afda40da82_0.get()
        local_t2p_l3211_90eb69b7e1_1 = local_t2p_l3211_90eb69b7e1_1._value if not local_t2p_l3211_90eb69b7e1_1._state else local_t2p_l3211_90eb69b7e1_1.get()
        local_t2p_l3212_dd6f0d125a_2 = local_t2p_l3212_dd6f0d125a_2._value if not local_t2p_l3212_dd6f0d125a_2._state else local_t2p_l3212_dd6f0d125a_2.get()
        local_t2p_l3213_eb12f73439_3 = local_t2p_l3213_eb12f73439_3._value if not local_t2p_l3213_eb12f73439_3._state else local_t2p_l3213_eb12f73439_3.get()
        local_t2p_l3214_48984233a4_4 = local_t2p_l3214_48984233a4_4._value if not local_t2p_l3214_48984233a4_4._state else local_t2p_l3214_48984233a4_4.get()
        local_t2p_l3215_10d0d0a9c3_5 = local_t2p_l3215_10d0d0a9c3_5._value if not local_t2p_l3215_10d0d0a9c3_5._state else local_t2p_l3215_10d0d0a9c3_5.get()
        local_t2p_l3216_bc47124302_6 = local_t2p_l3216_bc47124302_6._value if not local_t2p_l3216_bc47124302_6._state else local_t2p_l3216_bc47124302_6.get()
        local_t2p_l3218_b80922c4e0_8 = local_t2p_l3218_b80922c4e0_8._value if not local_t2p_l3218_b80922c4e0_8._state else local_t2p_l3218_b80922c4e0_8.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a3b75edf7, unit_51fda80c043a, unit_d68edc6a040f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a3b75edf7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_c as unit_d68edc6a040f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a3b75edf7 = True
    try:
        value_10 = local_t2p_l3210_afda40da82_0
        value_11 = local_t2p_l3211_90eb69b7e1_1
        value_12 = local_t2p_l3212_dd6f0d125a_2
        value_13 = local_t2p_l3213_eb12f73439_3
        value_14 = local_t2p_l3214_48984233a4_4
        value_15 = local_t2p_l3218_b80922c4e0_8
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l3215_10d0d0a9c3_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l3216_bc47124302_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l3218_b80922c4e0_8
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 0.0, True)
        value_23 = unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_c44d7fe7a9(state, value_10, value_11, value_12, value_13, value_14, value_16, value_18, value_20, value_22, True)
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_af8060f1df = False
def fn____npm_cache_packages_e149b34141797f1bdf_af8060f1df(state, local_t2p_l3317_e2ce9b9b63_0, local_t2p_l3318_b6e4c7e105_1, local_t2p_l3319_f8c299f28e_2, local_t2p_l3320_0f29162ea1_3, local_t2p_l3321_1313c503ec_4, local_t2p_l3322_67e6dba040_5, local_t2p_l3323_94f13788cc_6, local_t2p_l3324_37eb72f12d_7, local_t2p_l3325_9e6930b6bb_8, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_af8060f1df"
    if not _by_value:
        local_t2p_l3317_e2ce9b9b63_0 = local_t2p_l3317_e2ce9b9b63_0._value if not local_t2p_l3317_e2ce9b9b63_0._state else local_t2p_l3317_e2ce9b9b63_0.get()
        local_t2p_l3318_b6e4c7e105_1 = local_t2p_l3318_b6e4c7e105_1._value if not local_t2p_l3318_b6e4c7e105_1._state else local_t2p_l3318_b6e4c7e105_1.get()
        local_t2p_l3319_f8c299f28e_2 = local_t2p_l3319_f8c299f28e_2._value if not local_t2p_l3319_f8c299f28e_2._state else local_t2p_l3319_f8c299f28e_2.get()
        local_t2p_l3320_0f29162ea1_3 = local_t2p_l3320_0f29162ea1_3._value if not local_t2p_l3320_0f29162ea1_3._state else local_t2p_l3320_0f29162ea1_3.get()
        local_t2p_l3321_1313c503ec_4 = local_t2p_l3321_1313c503ec_4._value if not local_t2p_l3321_1313c503ec_4._state else local_t2p_l3321_1313c503ec_4.get()
        local_t2p_l3322_67e6dba040_5 = local_t2p_l3322_67e6dba040_5._value if not local_t2p_l3322_67e6dba040_5._state else local_t2p_l3322_67e6dba040_5.get()
        local_t2p_l3323_94f13788cc_6 = local_t2p_l3323_94f13788cc_6._value if not local_t2p_l3323_94f13788cc_6._state else local_t2p_l3323_94f13788cc_6.get()
        local_t2p_l3325_9e6930b6bb_8 = local_t2p_l3325_9e6930b6bb_8._value if not local_t2p_l3325_9e6930b6bb_8._state else local_t2p_l3325_9e6930b6bb_8.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_af8060f1df, unit_51fda80c043a, unit_b0a1f694f5e0
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_af8060f1df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_af8060f1df = True
    try:
        value_10 = local_t2p_l3317_e2ce9b9b63_0
        value_11 = local_t2p_l3318_b6e4c7e105_1
        value_12 = local_t2p_l3319_f8c299f28e_2
        value_13 = local_t2p_l3320_0f29162ea1_3
        value_14 = local_t2p_l3321_1313c503ec_4
        value_15 = local_t2p_l3325_9e6930b6bb_8
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l3322_67e6dba040_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l3323_94f13788cc_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l3325_9e6930b6bb_8
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 0.0, True)
        value_23 = unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_8749d10d92(state, value_10, value_11, value_12, value_13, value_14, value_16, value_18, value_20, value_22, True)
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2248127ecb = False
def fn____npm_cache_packages_e149b34141797f1bdf_2248127ecb(state, local_t2p_l3374_81d8bdd079_0, local_t2p_l3375_6890180c13_1, local_t2p_l3376_4739abbcce_2, local_t2p_l3377_341d354dee_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2248127ecb"
    if not _by_value:
        local_t2p_l3374_81d8bdd079_0 = local_t2p_l3374_81d8bdd079_0._value if not local_t2p_l3374_81d8bdd079_0._state else local_t2p_l3374_81d8bdd079_0.get()
        local_t2p_l3375_6890180c13_1 = local_t2p_l3375_6890180c13_1._value if not local_t2p_l3375_6890180c13_1._state else local_t2p_l3375_6890180c13_1.get()
        local_t2p_l3377_341d354dee_3 = local_t2p_l3377_341d354dee_3._value if not local_t2p_l3377_341d354dee_3._state else local_t2p_l3377_341d354dee_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2248127ecb, unit_51fda80c043a, unit_8fa2f7a08b7e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2248127ecb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_9 as unit_8fa2f7a08b7e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2248127ecb = True
    try:
        value_5 = local_t2p_l3377_341d354dee_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l3374_81d8bdd079_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3375_6890180c13_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l3377_341d354dee_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_cca4cebb4d(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c4d3577008 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c4d3577008(state, local_t2p_l3729_b204ce5382_0, local_t2p_l3730_b871854fc9_1, local_t2p_l3731_011b67aad9_2, local_t2p_l3732_29d3ada82f_3, local_t2p_l3733_df4760552a_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c4d3577008"
    if not _by_value:
        local_t2p_l3729_b204ce5382_0 = local_t2p_l3729_b204ce5382_0._value if not local_t2p_l3729_b204ce5382_0._state else local_t2p_l3729_b204ce5382_0.get()
        local_t2p_l3730_b871854fc9_1 = local_t2p_l3730_b871854fc9_1._value if not local_t2p_l3730_b871854fc9_1._state else local_t2p_l3730_b871854fc9_1.get()
        local_t2p_l3731_011b67aad9_2 = local_t2p_l3731_011b67aad9_2._value if not local_t2p_l3731_011b67aad9_2._state else local_t2p_l3731_011b67aad9_2.get()
        local_t2p_l3733_df4760552a_4 = local_t2p_l3733_df4760552a_4._value if not local_t2p_l3733_df4760552a_4._state else local_t2p_l3733_df4760552a_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4d3577008, unit_51fda80c043a, unit_f8e191a28db2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4d3577008:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_3 as unit_f8e191a28db2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4d3577008 = True
    try:
        value_6 = local_t2p_l3729_b204ce5382_0
        value_7 = local_t2p_l3733_df4760552a_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3730_b871854fc9_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l3731_011b67aad9_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l3733_df4760552a_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_fd2f9a1e64(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value
