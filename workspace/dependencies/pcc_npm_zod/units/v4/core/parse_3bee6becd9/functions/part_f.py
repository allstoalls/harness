# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_b93b3d9c1a = False
def fn____npm_cache_packages_e149b34141797f1bdf_b93b3d9c1a(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b93b3d9c1a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b93b3d9c1a, unit_2bd129bcdd53, unit_36bc92ef753e, unit_51fda80c043a, unit_5c9e608c7107, unit_5f1acd6a945c, unit_64e3f6c26f55, unit_6748c8aed5c7, unit_7b3fe7ddb961, unit_89ba89eaf5d5, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_9d4e3b4a2f2b, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_aec0e51b2d6e, unit_b46ff0af19d6, unit_ca6ee9c8fcbb, unit_d79bc5f7d0bd, unit_dbbe94e869d8, unit_e3124f21a6ed, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b93b3d9c1a:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_e as unit_2bd129bcdd53
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_0 as unit_36bc92ef753e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_5 as unit_5c9e608c7107
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_d as unit_64e3f6c26f55
        from pcc_npm_zod.units.v4.core import errors_9b5c07b2a9 as unit_6748c8aed5c7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_7 as unit_89ba89eaf5d5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_8 as unit_9d4e3b4a2f2b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_3 as unit_aec0e51b2d6e
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_c as unit_ca6ee9c8fcbb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_6 as unit_dbbe94e869d8
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_2 as unit_e3124f21a6ed
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b93b3d9c1a = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_ce482f7658
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_6a7575ade7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_2()
            return _Function(unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_6a7575ade7, invoke, clone, state._function_code(unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_6a7575ade7), (state, ))
        value_3 = value_2()
        value_4 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "_parse", 1.0, "(_Err) => {\n    const fn = (schema, value, _ctx, _params) => {\n        const ctx = _ctx ? { ..._ctx, async: false } : { async: false };\n        const result = schema._zod.run({ value, issues: [] }, ctx);\n        if (result instanceof Promise) {\n            throw new core.$ZodAsyncError();\n        }\n        if (result.issues.length) {\n            const e = new (_params?.Err ?? _Err)(result.issues.map((iss) => util.finalizeIssue(iss, ctx, core.config())));\n            util.captureStackTrace(e, _params?.callee ?? fn);\n            throw e;\n        }\n        return result.value;\n    };\n    return fn;\n}", False, True, value_3, True)
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_4, True)
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_09f586acf6
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_ce482f7658
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, "_parse", True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_10 = value_10._value if not value_10._state else value_10.get()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_10, True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "$ZodRealError", True)
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_13], 1)
        local_t2p_l44_98e87f3811_14 = _Cell(value_14)
        value_16 = local_t2p_l44_98e87f3811_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_17, "_parse", True, True)
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_6, value_18, True)
        value_20 = state.global____npm_cache_packages_e149b34141797f1bdf_9d485db76c
        value_20 = value_20._value if not value_20._state else value_20.get()
        def value_21():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e3124f21a6ed.fn____npm_cache_packages_e149b34141797f1bdf_321930a583(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_21()
            return _Function(unit_e3124f21a6ed.fn____npm_cache_packages_e149b34141797f1bdf_321930a583, invoke, clone, state._function_code(unit_e3124f21a6ed.fn____npm_cache_packages_e149b34141797f1bdf_321930a583), (state, ))
        value_22 = value_21()
        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "_parseAsync", 1.0, "(_Err) => {\n    const fn = async (schema, value, _ctx, params) => {\n        const ctx = _ctx ? { ..._ctx, async: true } : { async: true };\n        let result = schema._zod.run({ value, issues: [] }, ctx);\n        if (result instanceof Promise)\n            result = await result;\n        if (result.issues.length) {\n            const e = new (params?.Err ?? _Err)(result.issues.map((iss) => util.finalizeIssue(iss, ctx, core.config())));\n            util.captureStackTrace(e, params?.callee ?? fn);\n            throw e;\n        }\n        return result.value;\n    };\n    return fn;\n}", False, True, value_22, True)
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_23, True)
        value_25 = state.global____npm_cache_packages_e149b34141797f1bdf_08ecc17eb5
        value_25 = value_25._value if not value_25._state else value_25.get()
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_9d485db76c
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_26, "_parseAsync", True)
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_29 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_29 = value_29._value if not value_29._state else value_29.get()
        value_30 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_29, True)
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, "$ZodRealError", True)
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_32], 1)
        local_t2p_l45_43479e4ff3_33 = _Cell(value_33)
        value_35 = local_t2p_l45_43479e4ff3_33
        value_36 = value_35
        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_27, value_28, value_36, "_parseAsync", True, True)
        value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_25, value_37, True)
        value_39 = state.global____npm_cache_packages_e149b34141797f1bdf_00effc7110
        value_39 = value_39._value if not value_39._state else value_39.get()
        def value_40():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_7e55e8776a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_40()
            return _Function(unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_7e55e8776a, invoke, clone, state._function_code(unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_7e55e8776a), (state, ))
        value_41 = value_40()
        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "_safeParse", 1.0, "(_Err) => (schema, value, _ctx) => {\n    const ctx = _ctx ? { ..._ctx, async: false } : { async: false };\n    const result = schema._zod.run({ value, issues: [] }, ctx);\n    if (result instanceof Promise) {\n        throw new core.$ZodAsyncError();\n    }\n    return result.issues.length ? failure(_Err, result.issues, ctx) : { success: true, data: result.value };\n}", False, True, value_41, True)
        value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_39, value_42, True)
        value_44 = state.global____npm_cache_packages_e149b34141797f1bdf_5ffa2293e9
        value_44 = value_44._value if not value_44._state else value_44.get()
        value_45 = state.global____npm_cache_packages_e149b34141797f1bdf_00effc7110
        value_45 = value_45._value if not value_45._state else value_45.get()
        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_45, "_safeParse", True)
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_48 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_48 = value_48._value if not value_48._state else value_48.get()
        value_49 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_48, True)
        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_49, "$ZodRealError", True)
        value_51 = _Cell(value_50)
        value_52 = _Vector([value_51], 1)
        local_t2p_l46_1d7e83e9bb_52 = _Cell(value_52)
        value_54 = local_t2p_l46_1d7e83e9bb_52
        value_55 = value_54
        value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_46, value_47, value_55, "_safeParse", True, True)
        value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_44, value_56, True)
        value_58 = state.global____npm_cache_packages_e149b34141797f1bdf_8afb393646
        value_58 = value_58._value if not value_58._state else value_58.get()
        def value_59():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_1dbd7a2f4e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_59()
            return _Function(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_1dbd7a2f4e, invoke, clone, state._function_code(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_1dbd7a2f4e), (state, ))
        value_60 = value_59()
        value_61 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "_safeParseAsync", 1.0, "(_Err) => async (schema, value, _ctx) => {\n    const ctx = _ctx ? { ..._ctx, async: true } : { async: true };\n    let result = schema._zod.run({ value, issues: [] }, ctx);\n    if (result instanceof Promise)\n        result = await result;\n    return result.issues.length ? failure(_Err, result.issues, ctx) : { success: true, data: result.value };\n}", False, True, value_60, True)
        value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_58, value_61, True)
        value_63 = state.global____npm_cache_packages_e149b34141797f1bdf_22301cfe34
        value_63 = value_63._value if not value_63._state else value_63.get()
        value_64 = state.global____npm_cache_packages_e149b34141797f1bdf_8afb393646
        value_64 = value_64._value if not value_64._state else value_64.get()
        value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_64, "_safeParseAsync", True)
        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_67 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_67 = value_67._value if not value_67._state else value_67.get()
        value_68 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_67, True)
        value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_68, "$ZodRealError", True)
        value_70 = _Cell(value_69)
        value_71 = _Vector([value_70], 1)
        local_t2p_l47_e24738c294_71 = _Cell(value_71)
        value_73 = local_t2p_l47_e24738c294_71
        value_74 = value_73
        value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_65, value_66, value_74, "_safeParseAsync", True, True)
        value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_63, value_75, True)
        value_77 = state.global____npm_cache_packages_e149b34141797f1bdf_b3f285fecb
        value_77 = value_77._value if not value_77._state else value_77.get()
        value_78 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l48_6e13c3f6c3_78 = value_78
        value_80 = local_t2p_l48_6e13c3f6c3_78
        value_81 = "for"
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
        value_83 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_80, value_82, True)
        local_t2p_l49_dfa465f779_83 = value_83
        value_85 = local_t2p_l48_6e13c3f6c3_78
        value_86 = local_t2p_l49_dfa465f779_83
        value_87 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_85, value_86, True)
        local_t2p_l50_a93244f920_87 = value_87
        value_89 = local_t2p_l50_a93244f920_87
        value_90 = local_t2p_l48_6e13c3f6c3_78
        value_91 = local_t2p_l49_dfa465f779_83
        value_92 = "zod.compile.invalid"
        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
        value_94 = _Cell(value_93)
        value_95 = _Vector([value_94], 1)
        local_t2p_l51_495981ac44_95 = _Cell(value_95)
        value_97 = local_t2p_l51_495981ac44_95
        value_98 = value_97
        value_99 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_89, value_90, value_91, value_98, True)
        value_100 = value_99
        value_101 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_77, value_100, True)
        value_102 = state.global____npm_cache_packages_e149b34141797f1bdf_539094a9a3
        value_102 = value_102._value if not value_102._state else value_102.get()
        value_103 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        local_t2p_l52_4223434bf1_103 = value_103
        value_105 = local_t2p_l52_4223434bf1_103
        value_106 = "for"
        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
        value_108 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_105, value_107, True)
        local_t2p_l53_5fc9cb59f5_108 = value_108
        value_110 = local_t2p_l52_4223434bf1_103
        value_111 = local_t2p_l53_5fc9cb59f5_108
        value_112 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_110, value_111, True)
        local_t2p_l54_0591951947_112 = value_112
        value_114 = local_t2p_l54_0591951947_112
        value_115 = local_t2p_l52_4223434bf1_103
        value_116 = local_t2p_l53_5fc9cb59f5_108
        value_117 = "zod.compile.fallback"
        value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
        value_119 = _Cell(value_118)
        value_120 = _Vector([value_119], 1)
        local_t2p_l55_88de113ff7_120 = _Cell(value_120)
        value_122 = local_t2p_l55_88de113ff7_120
        value_123 = value_122
        value_124 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_114, value_115, value_116, value_123, True)
        value_125 = value_124
        value_126 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_102, value_125, True)
        value_127 = state.global____npm_cache_packages_e149b34141797f1bdf_4337d6a327
        value_127 = value_127._value if not value_127._state else value_127.get()
        def value_128():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_40f6c30588(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_128()
            return _Function(unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_40f6c30588, invoke, clone, state._function_code(unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_40f6c30588), (state, ))
        value_129 = value_128()
        value_130 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "validate", 3.0, "(schema, value, _ctx) => {\n    const validator = schema._zod.bag.validator;\n    if (validator !== undefined) {\n        if (validator(value) !== COMPILE_INVALID)\n            return true;\n        // a definite sentinel means the runtime would reject, so skip the re-parse; a ctx can still change the answer\n        if (validator.definite === true && _ctx === undefined)\n            return false;\n    }\n    return validateFallback(schema, value, _ctx);\n}", False, True, value_129, True)
        value_131 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_127, value_130, True)
        value_132 = state.global____npm_cache_packages_e149b34141797f1bdf_d42da45d8f
        value_132 = value_132._value if not value_132._state else value_132.get()
        def value_133():
            def invoke(argument0, argument1):
                return fn____npm_cache_packages_e149b34141797f1bdf_7d2b62e6e9(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_133()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_7d2b62e6e9, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_7d2b62e6e9), (state, ))
        value_134 = value_133()
        value_135 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "validateAsync", 3.0, value_134, True)
        value_136 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_132, value_135, True)
        value_137 = state.global____npm_cache_packages_e149b34141797f1bdf_aa78d7cd1d
        value_137 = value_137._value if not value_137._state else value_137.get()
        def value_138():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_44b8d7a452(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_138()
            return _Function(unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_44b8d7a452, invoke, clone, state._function_code(unit_ca6ee9c8fcbb.fn____npm_cache_packages_e149b34141797f1bdf_44b8d7a452), (state, ))
        value_139 = value_138()
        value_140 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "_encode", 1.0, "(_Err) => {\n    const parse = _parse(_Err);\n    const fn = (schema, value, _ctx, _params) => {\n        const ctx = _ctx ? { ..._ctx, direction: \"backward\" } : { direction: \"backward\" };\n        return parse(schema, value, ctx, finalizeParams(fn, _params));\n    };\n    return fn;\n}", False, True, value_139, True)
        value_141 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_137, value_140, True)
        value_142 = state.global____npm_cache_packages_e149b34141797f1bdf_e3fed72bda
        value_142 = value_142._value if not value_142._state else value_142.get()
        value_143 = state.global____npm_cache_packages_e149b34141797f1bdf_aa78d7cd1d
        value_143 = value_143._value if not value_143._state else value_143.get()
        value_144 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_143, "_encode", True)
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_146 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_146 = value_146._value if not value_146._state else value_146.get()
        value_147 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_146, True)
        value_148 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_147, "$ZodRealError", True)
        value_149 = _Cell(value_148)
        value_150 = _Vector([value_149], 1)
        local_t2p_l56_3eec12e389_150 = _Cell(value_150)
        value_152 = local_t2p_l56_3eec12e389_150
        value_153 = value_152
        value_154 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_144, value_145, value_153, "_encode", True, True)
        value_155 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_142, value_154, True)
        value_156 = state.global____npm_cache_packages_e149b34141797f1bdf_2f0df6cb56
        value_156 = value_156._value if not value_156._state else value_156.get()
        def value_157():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_e34b39db85(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_157()
            return _Function(unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_e34b39db85, invoke, clone, state._function_code(unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_e34b39db85), (state, ))
        value_158 = value_157()
        value_159 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "_decode", 1.0, "(_Err) => {\n    const parse = _parse(_Err);\n    const fn = (schema, value, _ctx, _params) => {\n        return parse(schema, value, _ctx, finalizeParams(fn, _params));\n    };\n    return fn;\n}", False, True, value_158, True)
        value_160 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_156, value_159, True)
        value_161 = state.global____npm_cache_packages_e149b34141797f1bdf_749cf58175
        value_161 = value_161._value if not value_161._state else value_161.get()
        value_162 = state.global____npm_cache_packages_e149b34141797f1bdf_2f0df6cb56
        value_162 = value_162._value if not value_162._state else value_162.get()
        value_163 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_162, "_decode", True)
        value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_165 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_165 = value_165._value if not value_165._state else value_165.get()
        value_166 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_165, True)
        value_167 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_166, "$ZodRealError", True)
        value_168 = _Cell(value_167)
        value_169 = _Vector([value_168], 1)
        local_t2p_l57_b6d032597d_169 = _Cell(value_169)
        value_171 = local_t2p_l57_b6d032597d_169
        value_172 = value_171
        value_173 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_163, value_164, value_172, "_decode", True, True)
        value_174 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_161, value_173, True)
        value_175 = state.global____npm_cache_packages_e149b34141797f1bdf_d277f552bf
        value_175 = value_175._value if not value_175._state else value_175.get()
        def value_176():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_1cd92d7f32(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_176()
            return _Function(unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_1cd92d7f32, invoke, clone, state._function_code(unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_1cd92d7f32), (state, ))
        value_177 = value_176()
        value_178 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "_encodeAsync", 1.0, "(_Err) => {\n    const parseAsync = _parseAsync(_Err);\n    const fn = async (schema, value, _ctx, _params) => {\n        const ctx = _ctx ? { ..._ctx, direction: \"backward\" } : { direction: \"backward\" };\n        return (await parseAsync(schema, value, ctx, finalizeParams(fn, _params)));\n    };\n    return fn;\n}", False, True, value_177, True)
        value_179 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_175, value_178, True)
        value_180 = state.global____npm_cache_packages_e149b34141797f1bdf_1f1794ad1a
        value_180 = value_180._value if not value_180._state else value_180.get()
        value_181 = state.global____npm_cache_packages_e149b34141797f1bdf_d277f552bf
        value_181 = value_181._value if not value_181._state else value_181.get()
        value_182 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_181, "_encodeAsync", True)
        value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_184 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_184 = value_184._value if not value_184._state else value_184.get()
        value_185 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_184, True)
        value_186 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_185, "$ZodRealError", True)
        value_187 = _Cell(value_186)
        value_188 = _Vector([value_187], 1)
        local_t2p_l58_6c79e4146d_188 = _Cell(value_188)
        value_190 = local_t2p_l58_6c79e4146d_188
        value_191 = value_190
        value_192 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_182, value_183, value_191, "_encodeAsync", True, True)
        value_193 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_180, value_192, True)
        value_194 = state.global____npm_cache_packages_e149b34141797f1bdf_0aa1dca394
        value_194 = value_194._value if not value_194._state else value_194.get()
        def value_195():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_86fed1a8c0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_195()
            return _Function(unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_86fed1a8c0, invoke, clone, state._function_code(unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_86fed1a8c0), (state, ))
        value_196 = value_195()
        value_197 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "_decodeAsync", 1.0, "(_Err) => {\n    const parseAsync = _parseAsync(_Err);\n    const fn = async (schema, value, _ctx, _params) => {\n        return await parseAsync(schema, value, _ctx, finalizeParams(fn, _params));\n    };\n    return fn;\n}", False, True, value_196, True)
        value_198 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_194, value_197, True)
        value_199 = state.global____npm_cache_packages_e149b34141797f1bdf_a1fa2bbd0f
        value_199 = value_199._value if not value_199._state else value_199.get()
        value_200 = state.global____npm_cache_packages_e149b34141797f1bdf_0aa1dca394
        value_200 = value_200._value if not value_200._state else value_200.get()
        value_201 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_200, "_decodeAsync", True)
        value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_203 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_203 = value_203._value if not value_203._state else value_203.get()
        value_204 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_203, True)
        value_205 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_204, "$ZodRealError", True)
        value_206 = _Cell(value_205)
        value_207 = _Vector([value_206], 1)
        local_t2p_l59_1390630493_207 = _Cell(value_207)
        value_209 = local_t2p_l59_1390630493_207
        value_210 = value_209
        value_211 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_201, value_202, value_210, "_decodeAsync", True, True)
        value_212 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_199, value_211, True)
        value_213 = state.global____npm_cache_packages_e149b34141797f1bdf_723dbf87ac
        value_213 = value_213._value if not value_213._state else value_213.get()
        def value_214():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_39d7e9d9fb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_214()
            return _Function(unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_39d7e9d9fb, invoke, clone, state._function_code(unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_39d7e9d9fb), (state, ))
        value_215 = value_214()
        value_216 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "_safeEncode", 1.0, "(_Err) => (schema, value, _ctx) => {\n    const ctx = _ctx ? { ..._ctx, direction: \"backward\" } : { direction: \"backward\" };\n    return _safeParse(_Err)(schema, value, ctx);\n}", False, True, value_215, True)
        value_217 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_213, value_216, True)
        value_218 = state.global____npm_cache_packages_e149b34141797f1bdf_9bad1d4313
        value_218 = value_218._value if not value_218._state else value_218.get()
        value_219 = state.global____npm_cache_packages_e149b34141797f1bdf_723dbf87ac
        value_219 = value_219._value if not value_219._state else value_219.get()
        value_220 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_219, "_safeEncode", True)
        value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_222 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_222 = value_222._value if not value_222._state else value_222.get()
        value_223 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_222, True)
        value_224 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_223, "$ZodRealError", True)
        value_225 = _Cell(value_224)
        value_226 = _Vector([value_225], 1)
        local_t2p_l60_9f8a8b22eb_226 = _Cell(value_226)
        value_228 = local_t2p_l60_9f8a8b22eb_226
        value_229 = value_228
        value_230 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_220, value_221, value_229, "_safeEncode", True, True)
        value_231 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_218, value_230, True)
        value_232 = state.global____npm_cache_packages_e149b34141797f1bdf_3629f582c1
        value_232 = value_232._value if not value_232._state else value_232.get()
        def value_233():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_ffcb4bc436(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_233()
            return _Function(unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_ffcb4bc436, invoke, clone, state._function_code(unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_ffcb4bc436), (state, ))
        value_234 = value_233()
        value_235 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "_safeDecode", 1.0, "(_Err) => (schema, value, _ctx) => {\n    return _safeParse(_Err)(schema, value, _ctx);\n}", False, True, value_234, True)
        value_236 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_232, value_235, True)
        value_237 = state.global____npm_cache_packages_e149b34141797f1bdf_7f72db4167
        value_237 = value_237._value if not value_237._state else value_237.get()
        value_238 = state.global____npm_cache_packages_e149b34141797f1bdf_3629f582c1
        value_238 = value_238._value if not value_238._state else value_238.get()
        value_239 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_238, "_safeDecode", True)
        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_241 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_241 = value_241._value if not value_241._state else value_241.get()
        value_242 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_241, True)
        value_243 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_242, "$ZodRealError", True)
        value_244 = _Cell(value_243)
        value_245 = _Vector([value_244], 1)
        local_t2p_l61_2f58a2b6a6_245 = _Cell(value_245)
        value_247 = local_t2p_l61_2f58a2b6a6_245
        value_248 = value_247
        value_249 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_239, value_240, value_248, "_safeDecode", True, True)
        value_250 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_237, value_249, True)
        value_251 = state.global____npm_cache_packages_e149b34141797f1bdf_0c9600ad86
        value_251 = value_251._value if not value_251._state else value_251.get()
        def value_252():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_2be837e3e2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_252()
            return _Function(unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_2be837e3e2, invoke, clone, state._function_code(unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_2be837e3e2), (state, ))
        value_253 = value_252()
        value_254 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "_safeEncodeAsync", 1.0, "(_Err) => async (schema, value, _ctx) => {\n    const ctx = _ctx ? { ..._ctx, direction: \"backward\" } : { direction: \"backward\" };\n    return _safeParseAsync(_Err)(schema, value, ctx);\n}", False, True, value_253, True)
        value_255 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_251, value_254, True)
        value_256 = state.global____npm_cache_packages_e149b34141797f1bdf_ce3ab404a2
        value_256 = value_256._value if not value_256._state else value_256.get()
        value_257 = state.global____npm_cache_packages_e149b34141797f1bdf_0c9600ad86
        value_257 = value_257._value if not value_257._state else value_257.get()
        value_258 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_257, "_safeEncodeAsync", True)
        value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_260 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_260 = value_260._value if not value_260._state else value_260.get()
        value_261 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_260, True)
        value_262 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_261, "$ZodRealError", True)
        value_263 = _Cell(value_262)
        value_264 = _Vector([value_263], 1)
        local_t2p_l62_b3013a9588_264 = _Cell(value_264)
        value_266 = local_t2p_l62_b3013a9588_264
        value_267 = value_266
        value_268 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_258, value_259, value_267, "_safeEncodeAsync", True, True)
        value_269 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_256, value_268, True)
        value_270 = state.global____npm_cache_packages_e149b34141797f1bdf_4e07ca6357
        value_270 = value_270._value if not value_270._state else value_270.get()
        def value_271():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_8c38dc4a5a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_271()
            return _Function(unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_8c38dc4a5a, invoke, clone, state._function_code(unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_8c38dc4a5a), (state, ))
        value_272 = value_271()
        value_273 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "_safeDecodeAsync", 1.0, "(_Err) => async (schema, value, _ctx) => {\n    return _safeParseAsync(_Err)(schema, value, _ctx);\n}", False, True, value_272, True)
        value_274 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_270, value_273, True)
        value_275 = state.global____npm_cache_packages_e149b34141797f1bdf_4bcad29c9f
        value_275 = value_275._value if not value_275._state else value_275.get()
        value_276 = state.global____npm_cache_packages_e149b34141797f1bdf_4e07ca6357
        value_276 = value_276._value if not value_276._state else value_276.get()
        value_277 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_276, "_safeDecodeAsync", True)
        value_278 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_279 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_279 = value_279._value if not value_279._state else value_279.get()
        value_280 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_279, True)
        value_281 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_280, "$ZodRealError", True)
        value_282 = _Cell(value_281)
        value_283 = _Vector([value_282], 1)
        local_t2p_l63_db453540ac_283 = _Cell(value_283)
        value_285 = local_t2p_l63_db453540ac_283
        value_286 = value_285
        value_287 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_277, value_278, value_286, "_safeDecodeAsync", True, True)
        value_288 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_275, value_287, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6063a8fd3e = False
def fn____npm_cache_packages_e149b34141797f1bdf_6063a8fd3e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6063a8fd3e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6063a8fd3e, unit_05c5b9600a1d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6063a8fd3e:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6063a8fd3e = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_96dd99a88c = False
def fn____npm_cache_packages_e149b34141797f1bdf_96dd99a88c(state, local_t2p_l208_22c452a454_0, local_t2p_l209_724b6680cc_1, local_t2p_l210_0f00f135c2_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_96dd99a88c"
    if not _by_value:
        local_t2p_l208_22c452a454_0 = local_t2p_l208_22c452a454_0._value if not local_t2p_l208_22c452a454_0._state else local_t2p_l208_22c452a454_0.get()
        local_t2p_l209_724b6680cc_1 = local_t2p_l209_724b6680cc_1._value if not local_t2p_l209_724b6680cc_1._state else local_t2p_l209_724b6680cc_1.get()
        local_t2p_l210_0f00f135c2_2 = local_t2p_l210_0f00f135c2_2._value if not local_t2p_l210_0f00f135c2_2._state else local_t2p_l210_0f00f135c2_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_96dd99a88c, unit_9d4e3b4a2f2b, unit_a1cb8cd74ab7, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_96dd99a88c:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_8 as unit_9d4e3b4a2f2b
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_b as unit_a1cb8cd74ab7
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_96dd99a88c = True
    try:
        value_4 = local_t2p_l210_0f00f135c2_2
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_5, True)
        if value_6:
            value_7 = local_t2p_l210_0f00f135c2_2
            value_8 = local_t2p_l208_22c452a454_0
            value_9 = _Cell(value_8)
            value_10 = local_t2p_l209_724b6680cc_1
            value_11 = _Cell(value_10)
            def value_12(capture0, capture1):
                def invoke(argument2):
                    return unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_64e3218b09(state, capture0, capture1, _Cell(argument2))
                def clone():
                    value_13 = capture0._value if not capture0._state else capture0.get()
                    value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                    value_15 = _Cell(value_14)
                    value_16 = capture1._value if not capture1._state else capture1.get()
                    value_17 = _Cell(value_16)
                    return value_12(value_15, value_17)
                return _Function(unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_64e3218b09, invoke, clone, state._function_code(unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_64e3218b09), (state, capture0, capture1,))
            value_18 = value_12(value_9, value_11)
            value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_18, True)
        else:
            value_20 = local_t2p_l210_0f00f135c2_2
            value_21 = local_t2p_l208_22c452a454_0
            value_22 = _Cell(value_21)
            value_23 = local_t2p_l209_724b6680cc_1
            value_24 = _Cell(value_23)
            def value_25(capture0, capture1):
                def invoke(argument2):
                    return unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_a038639ede(state, capture0, capture1, _Cell(argument2))
                def clone():
                    value_26 = capture0._value if not capture0._state else capture0.get()
                    value_27 = _storage._copy_e18b50ad06c684(value_26, True)
                    value_28 = _Cell(value_27)
                    value_29 = capture1._value if not capture1._state else capture1.get()
                    value_30 = _Cell(value_29)
                    return value_25(value_28, value_30)
                return _Function(unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_a038639ede, invoke, clone, state._function_code(unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_a038639ede), (state, capture0, capture1,))
            value_31 = value_25(value_22, value_24)
            value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_31, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4f5cb6feb4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4f5cb6feb4(state, local_t2p_l237_c486ecb3d7_0, local_t2p_l238_82cc8a8f4f_1, local_t2p_l239_4a1fc9c484_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4f5cb6feb4"
    if not _by_value:
        local_t2p_l237_c486ecb3d7_0 = local_t2p_l237_c486ecb3d7_0._value if not local_t2p_l237_c486ecb3d7_0._state else local_t2p_l237_c486ecb3d7_0.get()
        local_t2p_l238_82cc8a8f4f_1 = local_t2p_l238_82cc8a8f4f_1._value if not local_t2p_l238_82cc8a8f4f_1._state else local_t2p_l238_82cc8a8f4f_1.get()
        local_t2p_l239_4a1fc9c484_2 = local_t2p_l239_4a1fc9c484_2._value if not local_t2p_l239_4a1fc9c484_2._state else local_t2p_l239_4a1fc9c484_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f5cb6feb4, unit_2bd129bcdd53, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f5cb6feb4:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_e as unit_2bd129bcdd53
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f5cb6feb4 = True
    try:
        value_4 = local_t2p_l239_4a1fc9c484_2
        value_5 = local_t2p_l239_4a1fc9c484_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, "params_1095", value_6, True)
        value_8 = local_t2p_l239_4a1fc9c484_2
        value_9 = local_t2p_l237_c486ecb3d7_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l238_82cc8a8f4f_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_bda7f13f87(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                value_16 = _Cell(value_15)
                value_17 = capture1._value if not capture1._state else capture1.get()
                value_18 = _Cell(value_17)
                return value_13(value_16, value_18)
            return _Function(unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_bda7f13f87, invoke, clone, state._function_code(unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_bda7f13f87), (state, capture0, capture1,))
        value_19 = value_13(value_10, value_12)
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_19, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2261c846c1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2261c846c1(state, local_t2p_l276_55f02fefb6_0, local_t2p_l277_0aa4415d08_1, local_t2p_l278_ed361bf816_2, local_t2p_l279_6d31a1df08_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2261c846c1"
    if not _by_value:
        local_t2p_l276_55f02fefb6_0 = local_t2p_l276_55f02fefb6_0._value if not local_t2p_l276_55f02fefb6_0._state else local_t2p_l276_55f02fefb6_0.get()
        local_t2p_l277_0aa4415d08_1 = local_t2p_l277_0aa4415d08_1._value if not local_t2p_l277_0aa4415d08_1._state else local_t2p_l277_0aa4415d08_1.get()
        local_t2p_l279_6d31a1df08_3 = local_t2p_l279_6d31a1df08_3._value if not local_t2p_l279_6d31a1df08_3._state else local_t2p_l279_6d31a1df08_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2261c846c1, unit_51fda80c043a, unit_dbbe94e869d8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2261c846c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_6 as unit_dbbe94e869d8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2261c846c1 = True
    try:
        value_5 = local_t2p_l277_0aa4415d08_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l279_6d31a1df08_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l276_55f02fefb6_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l279_6d31a1df08_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l279_6d31a1df08_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l279_6d31a1df08_3
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 2.0, True)
        value_18 = _Cell(value_17)
        value_19 = unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_d4d7a5a7ba(state, value_6, value_8, value_10, value_12, value_15, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7d2b62e6e9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7d2b62e6e9(state, local_t2p_l481_b96326ab50_0, local_t2p_l482_951451dd01_1, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7d2b62e6e9"
    if not _by_value:
        local_t2p_l481_b96326ab50_0 = local_t2p_l481_b96326ab50_0._value if not local_t2p_l481_b96326ab50_0._state else local_t2p_l481_b96326ab50_0.get()
        local_t2p_l482_951451dd01_1 = local_t2p_l482_951451dd01_1._value if not local_t2p_l482_951451dd01_1._state else local_t2p_l482_951451dd01_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d2b62e6e9, unit_0c8101eb7a9e, unit_51fda80c043a, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d2b62e6e9:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_1 as unit_0c8101eb7a9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d2b62e6e9 = True
    try:
        value_3 = local_t2p_l481_b96326ab50_0
        value_4 = local_t2p_l482_951451dd01_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_3, value_4, True)
        local_t2p_l483_22f2ebc3d5_5 = value_5
        value_7 = None
        try:
            try:
                value_9 = local_t2p_l483_22f2ebc3d5_5
                value_10 = local_t2p_l482_951451dd01_1
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_9, "@t2:async:5558:5564:parameterInput", value_11, True)
                value_13 = local_t2p_l483_22f2ebc3d5_5
                value_14 = local_t2p_l482_951451dd01_1
                value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 1.0, True)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_13, "@t2:async:5566:5571:parameterInput", value_15, True)
                value_17 = local_t2p_l483_22f2ebc3d5_5
                value_18 = local_t2p_l482_951451dd01_1
                value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 2.0, True)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_17, "@t2:async:5573:5577:parameterInput", value_19, True)
                value_21 = local_t2p_l483_22f2ebc3d5_5
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_21, "schema_5558", "schema", True, True)
                value_23 = local_t2p_l483_22f2ebc3d5_5
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_23, "value_5566", "value", True, True)
                value_25 = local_t2p_l483_22f2ebc3d5_5
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_25, "_ctx_5573", "_ctx", True, True)
                value_27 = local_t2p_l483_22f2ebc3d5_5
                def value_28():
                    def invoke(argument0):
                        return unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_75ad509b0e(state, _Cell(argument0))
                    def clone():
                        return value_28()
                    return _Function(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_75ad509b0e, invoke, clone, state._function_code(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_75ad509b0e), (state, ))
                value_29 = value_28()
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_27, value_29, True)
                raise _Return(value_30)
            except _Thrown as value_8:
                if value_8.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l484_6f79ce13b2_30 = _Cell(value_8.value)
                    value_32 = local_t2p_l483_22f2ebc3d5_5
                    value_33 = local_t2p_l484_6f79ce13b2_30._value if not local_t2p_l484_6f79ce13b2_30._state else local_t2p_l484_6f79ce13b2_30.get()
                    value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_32, value_33, True)
                    value_35 = local_t2p_l483_22f2ebc3d5_5
                    value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_35, True)
                    raise _Return(value_36)
                else:
                    raise
        except BaseException as value_8:
            value_7 = value_8
        if not isinstance(value_7, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_7):
                    pass
            except BaseException as value_8:
                value_7 = value_8
        if value_7 is not None:
            raise value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_78d8995297 = False
def fn____npm_cache_packages_e149b34141797f1bdf_78d8995297(state, local_t2p_l570_031a6232cd_0, local_t2p_l571_1d9b267f7c_1, local_t2p_l572_9c6a68fa26_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_78d8995297"
    if not _by_value:
        local_t2p_l570_031a6232cd_0 = local_t2p_l570_031a6232cd_0._value if not local_t2p_l570_031a6232cd_0._state else local_t2p_l570_031a6232cd_0.get()
        local_t2p_l571_1d9b267f7c_1 = local_t2p_l571_1d9b267f7c_1._value if not local_t2p_l571_1d9b267f7c_1._state else local_t2p_l571_1d9b267f7c_1.get()
        local_t2p_l572_9c6a68fa26_2 = local_t2p_l572_9c6a68fa26_2._value if not local_t2p_l572_9c6a68fa26_2._state else local_t2p_l572_9c6a68fa26_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_78d8995297, unit_a28d0c353178, unit_dbbe94e869d8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_78d8995297:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_6 as unit_dbbe94e869d8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_78d8995297 = True
    try:
        value_4 = local_t2p_l572_9c6a68fa26_2
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_4, "ctx_6682", "ctx", False, True)
        value_6 = local_t2p_l572_9c6a68fa26_2
        value_7 = local_t2p_l570_031a6232cd_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l571_1d9b267f7c_1
        value_10 = _Cell(value_9)
        def value_11(capture0, capture1):
            def invoke(argument2):
                return unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_d63f122b8f(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                value_14 = capture1._value if not capture1._state else capture1.get()
                value_15 = _Cell(value_14)
                return value_11(value_13, value_15)
            return _Function(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_d63f122b8f, invoke, clone, state._function_code(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_d63f122b8f), (state, capture0, capture1,))
        value_16 = value_11(value_8, value_10)
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_16, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ba15841e72 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ba15841e72(state, local_t2p_l634_a026369f9e_0, local_t2p_l635_82f0ee5a18_1, local_t2p_l636_6650c94c34_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ba15841e72"
    if not _by_value:
        local_t2p_l634_a026369f9e_0 = local_t2p_l634_a026369f9e_0._value if not local_t2p_l634_a026369f9e_0._state else local_t2p_l634_a026369f9e_0.get()
        local_t2p_l635_82f0ee5a18_1 = local_t2p_l635_82f0ee5a18_1._value if not local_t2p_l635_82f0ee5a18_1._state else local_t2p_l635_82f0ee5a18_1.get()
        local_t2p_l636_6650c94c34_2 = local_t2p_l636_6650c94c34_2._value if not local_t2p_l636_6650c94c34_2._state else local_t2p_l636_6650c94c34_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ba15841e72, unit_89ba89eaf5d5, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ba15841e72:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_7 as unit_89ba89eaf5d5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ba15841e72 = True
    try:
        value_4 = local_t2p_l636_6650c94c34_2
        value_5 = local_t2p_l636_6650c94c34_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "@t2:async:7071:7078:parameterInput", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_6, True)
        value_8 = local_t2p_l636_6650c94c34_2
        value_9 = local_t2p_l634_a026369f9e_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l635_82f0ee5a18_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_9f7b9bdabd(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_9f7b9bdabd, invoke, clone, state._function_code(unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_9f7b9bdabd), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_217f9a0ca2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_217f9a0ca2(state, local_t2p_l774_f1bfee5ad1_0, local_t2p_l775_706758f197_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_217f9a0ca2"
    if not _by_value:
        local_t2p_l774_f1bfee5ad1_0 = local_t2p_l774_f1bfee5ad1_0._value if not local_t2p_l774_f1bfee5ad1_0._state else local_t2p_l774_f1bfee5ad1_0.get()
        local_t2p_l775_706758f197_1 = local_t2p_l775_706758f197_1._value if not local_t2p_l775_706758f197_1._state else local_t2p_l775_706758f197_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_217f9a0ca2, unit_a28d0c353178, unit_dbbe94e869d8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_217f9a0ca2:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_6 as unit_dbbe94e869d8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_217f9a0ca2 = True
    try:
        value_3 = local_t2p_l775_706758f197_1
        value_4 = local_t2p_l775_706758f197_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "value_8105", value_5, True)
        value_7 = local_t2p_l775_706758f197_1
        value_8 = local_t2p_l774_f1bfee5ad1_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_721eb31d00(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_721eb31d00, invoke, clone, state._function_code(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_721eb31d00), (state, capture0,))
        value_14 = value_10(value_9)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f277839ea3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f277839ea3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f277839ea3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f277839ea3, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f277839ea3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f277839ea3 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "validate", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ceb4796eff = False
def fn____npm_cache_packages_e149b34141797f1bdf_ceb4796eff(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ceb4796eff"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ceb4796eff, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ceb4796eff:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ceb4796eff = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "validateAsync", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
