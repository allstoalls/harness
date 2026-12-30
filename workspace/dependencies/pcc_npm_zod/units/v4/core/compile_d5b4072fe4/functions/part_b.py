# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_8df311c3e3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8df311c3e3(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, local_t2p_l11_3de17e38ad_2, local_t2p_l12_ce5cecb714_3, local_t2p_l13_7c5e0b83ce_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8df311c3e3"
    if not _by_value:
        local_t2p_l12_ce5cecb714_3 = local_t2p_l12_ce5cecb714_3._value if not local_t2p_l12_ce5cecb714_3._state else local_t2p_l12_ce5cecb714_3.get()
        local_t2p_l13_7c5e0b83ce_4 = local_t2p_l13_7c5e0b83ce_4._value if not local_t2p_l13_7c5e0b83ce_4._state else local_t2p_l13_7c5e0b83ce_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8df311c3e3, unit_20d5a04e0279, unit_4d89f1d7a209, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_b0a1f694f5e0, unit_d79bc5f7d0bd, unit_fa6768f26563, unit_ffbe78d6f837
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8df311c3e3:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_e as unit_20d5a04e0279
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_a as unit_ffbe78d6f837
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8df311c3e3 = True
    try:
        value_6 = None
        try:
            try:
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "parser", False, True)
                local_t2p_l14_1e0578a88a_8 = value_8
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "clone", False, True)
                local_t2p_l15_c11a0aeb31_10 = value_10
                value_12 = local_t2p_l14_1e0578a88a_8
                def value_13():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_5e4dd1c6f3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_13()
                    return _Function(unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_5e4dd1c6f3, invoke, clone, state._function_code(unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_5e4dd1c6f3), (state, ))
                value_14 = value_13()
                value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:8138", "compileFn", 2.0, "function compileFn(schema, options) {\n    // Cycle-breaking is keyed on the parse context, which generated code never receives. `shape` can be a getter that throws (z.pick() with an unrecognized mask key), so treat \"can't tell\" as recursive.\n    let recursive = true;\n    try {\n        recursive = isRecursiveSchema(schema);\n    }\n    catch { }\n    if (recursive) {\n        throw new ZodCompileUnsupportedError(\"a schema whose subtree contains a reference cycle\");\n    }\n    const ctx = {\n        constants: new Map(),\n        constantCounter: 0,\n        varCounter: 0,\n        definite: true,\n    };\n    const doc = new Doc([\"input\"]);\n    const outputAccessor = generateCheck(doc, ctx, schema, \"input\", !options?.assertOnly);\n    // In assert mode a root that built nothing has already returned INVALID on every failure, so reaching the end means valid.\n    doc.write(outputAccessor === null ? `return true;` : `return ${outputAccessor};`);\n    // Build the function with hoisted constants Always include INVALID as the first constant\n    const constantNames = [\"INVALID\", ...ctx.constants.keys()];\n    const constantValues = [INVALID, ...ctx.constants.values()];\n    const code = doc.content.join(\"\\n\");\n    const fullCode = options?.debug\n        ? constantNames.length > 0\n            ? `// Constants: ${constantNames.join(\", \")}\\n${code}`\n            : code\n        : \"\";\n    const F = Function;\n    const factoryCode = `return (input) => {\\n${code}\\n}`;\n    let fn;\n    try {\n        const factory = new F(...constantNames, factoryCode);\n        fn = factory(...constantValues);\n    }\n    catch (err) {\n        // Malformed generated code (or a CSP environment rejecting `new Function`) surfaces as a typed error so the global shim falls back to the runtime instead of crashing with a raw SyntaxError/EvalError.\n        throw new ZodCompileUnsupportedError(`this schema (generated code failed to evaluate: ${err.message})`);\n    }\n    if (options?.debug) {\n        fn.code = fullCode;\n    }\n    fn.definite = ctx.definite;\n    return fn;\n}", True, True, value_14, True)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_17 = local_t2p_l12_ce5cecb714_3
                value_18 = _Cell(value_17)
                value_19 = _Vector([value_18], 1)
                local_t2p_l16_0ee134e0ea_19 = _Cell(value_19)
                value_21 = local_t2p_l16_0ee134e0ea_19
                value_22 = value_21
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_15, value_16, value_22, "compileFn", True, True)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_23, True)
                value_25 = local_t2p_l15_c11a0aeb31_10
                def value_26():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_4586195d40(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_26()
                    return _Function(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_4586195d40, invoke, clone, state._function_code(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_4586195d40), (state, ))
                value_27 = value_26()
                value_28 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:3950", "withParser", 2.0, "function withParser(schema, parser) {\n    // generated code never receives the parse context, so only the runtime can close a reference cycle; compileFn refuses these too\n    if (isRecursiveSchema(schema)) {\n        throw new ZodCompileUnsupportedError(\"a schema whose subtree contains a reference cycle\");\n    }\n    const clone = util.clone(schema);\n    // Capture the source-of-truth runtime eagerly. If schema._zod.run is itself a shim installed by global-mode (`__originalRun` set), unwrap past it. Otherwise capturing the live property lazily would let a later self- replacement of schema._zod.run feed our wrapper back into itself.\n    const liveRun = schema._zod.run;\n    const originalRun = liveRun.__originalRun ?? liveRun;\n    // Delegate to the *original* schema's run on bypass/fallback, not the clone's. The original closed over its own `inst` at construction time, and issue payloads use that reference to derive things like the class name for `z.instanceof(Test)`; calling the clone's freshly-initialized run would push issues with `inst === clone` and diverge from the original schema's error messages.\n    const wrapped = (payload, ctx) => {\n        if (ctx?.async ||\n            ctx?.direction === \"backward\" ||\n            ctx?.skipChecks ||\n            ctx?.[FALLBACK_FLAG]) {\n            return originalRun(payload, ctx);\n        }\n        // A memoized back-edge: only the runtime can close a reference cycle, and a transform on one must raise $ZodCyclicError from its own parse.\n        if (ctx && isBackEdge(ctx, payload.value)) {\n            return originalRun(payload, ctx);\n        }\n        const out = parser(payload.value);\n        if (out !== INVALID) {\n            payload.value = out;\n            return payload;\n        }\n        // Mark this parse as runtime-driven: under global mode every nested schema carries its own compiled wrapper, and without the flag the parent's runtime fallback re-enters each child's fast path, running user callbacks a third time on invalid input.\n        if (ctx)\n            ctx[FALLBACK_FLAG] = true;\n        return originalRun(payload, ctx);\n    };\n    // Let later compiles of (or through) this run unwrap to the true runtime — both the global shim and repeated z.compile calls rely on this. The bag also carries the parser and the validator, so the standalone validate can skip the payload and wrapper on the happy path.\n    wrapped.__originalRun = originalRun;\n    clone._zod.bag.fallbackRun = originalRun;\n    // a supplied parser answers `validate` too: one implementation means parse and validate cannot disagree, and its undefined `definite` keeps the runtime re-parse on every rejection\n    clone._zod.bag.validator = parser;\n    clone._zod.run = wrapped;\n    // The fast parse/safeParse closures fall back through the source schema's methods. If the source is shim- or wrapper-managed, those methods route into a compiled run and would execute user callbacks a third time on invalid input — the plain method → wrapper path is exactly 2x, so skip.\n    if (!liveRun.__originalRun)\n        installCompiledUserMethods(clone, schema, parser);\n    return clone;\n}", True, True, value_27, True)
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_30 = local_t2p_l12_ce5cecb714_3
                value_31 = _Cell(value_30)
                value_32 = local_t2p_l14_1e0578a88a_8
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32, True)
                value_34 = _Cell(value_33)
                value_35 = _Vector([value_31, value_34], 2)
                local_t2p_l17_abcbcd630c_35 = _Cell(value_35)
                value_37 = local_t2p_l17_abcbcd630c_35
                value_38 = value_37
                value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_28, value_29, value_38, "withParser", True, True)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_25, value_39, True)
                value_41 = local_t2p_l15_c11a0aeb31_10
                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41, True)
                value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "_zod", True)
                value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_43, "bag", True)
                local_t2p_l18_8601e4b9fd_44 = value_44
                value_46 = "validator"
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                local_t2p_l19_4c1a73dcb3_47 = value_47
                def value_49():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_332c7dd069(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_49()
                    return _Function(unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_332c7dd069, invoke, clone, state._function_code(unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_332c7dd069), (state, ))
                value_50 = value_49()
                value_51 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:1960", "compileValidator", 2.0, "function compileValidator(schema, parser) {\n    try {\n        return compileFn(schema, { assertOnly: true });\n    }\n    catch {\n        return parser;\n    }\n}", True, True, value_50, True)
                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                def value_53():
                    nonlocal local_t2p_l12_ce5cecb714_3, local_t2p_l13_7c5e0b83ce_4
                    value_54 = local_t2p_l12_ce5cecb714_3
                    value_55 = _Cell(value_54)
                    value_56 = local_t2p_l14_1e0578a88a_8
                    value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
                    value_58 = _Cell(value_57)
                    value_59 = _Vector([value_55, value_58], 2)
                    local_t2p_l20_414de710bd_59 = _Cell(value_59)
                    value_61 = local_t2p_l20_414de710bd_59
                    value_62 = value_61
                    return value_62
                value_63 = value_53()
                value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_51, value_52, value_63, "compileValidator", True, True)
                local_t2p_l21_5df930dc86_64 = value_64
                value_66 = local_t2p_l18_8601e4b9fd_44
                value_67 = local_t2p_l19_4c1a73dcb3_47
                value_68 = local_t2p_l21_5df930dc86_64
                value_69 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_66, value_67, value_68, True, True)
                value_70 = local_t2p_l21_5df930dc86_64
                value_71 = value_70
                value_72 = value_71
                value_73 = local_t2p_l15_c11a0aeb31_10
                value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73, True)
                raise _Return(value_74)
            except _Thrown as value_7:
                if value_7.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l22_ac72df1520_74 = _Cell(value_7.value)
                    value_76 = local_t2p_l13_7c5e0b83ce_4
                    local_t2p_l23_70c7383ef8_76 = value_76
                    value_78 = local_t2p_l23_70c7383ef8_76
                    value_79 = value_78.tag
                    value_80 = value_79 == 0
                    value_81 = value_80
                    if not value_80:
                        value_82 = local_t2p_l23_70c7383ef8_76
                        value_83 = value_82.tag
                        value_84 = value_83 == 1
                        value_81 = value_84
                    if value_81:
                        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_85 = value_86
                    else:
                        value_87 = local_t2p_l23_70c7383ef8_76
                        value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_87, "strict", True)
                        value_85 = value_88
                    value_89 = value_85
                    value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_89, True)
                    if value_90:
                        def value_91():
                            nonlocal local_t2p_l12_ce5cecb714_3, local_t2p_l13_7c5e0b83ce_4
                            value_92 = local_t2p_l22_ac72df1520_74._value if not local_t2p_l22_ac72df1520_74._state else local_t2p_l22_ac72df1520_74.get()
                            raise _Thrown("_exception_e18b50ad06c684", value_92, True)
                        value_91()
                    else:
                        pass
                    value_93 = local_t2p_l12_ce5cecb714_3
                    raise _Return(value_93)
                else:
                    raise
        except BaseException as value_7:
            value_6 = value_7
        if not isinstance(value_6, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_6):
                    pass
            except BaseException as value_7:
                value_6 = value_7
        if value_6 is not None:
            raise value_6
        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_94)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ec59414b10 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ec59414b10(state, local_t2p_l908_7db36b2428_0, local_t2p_l909_909fbe256a_1, local_t2p_l910_a5cac83124_2, local_t2p_l911_219720eed0_3, local_t2p_l912_0f23a44815_4, local_t2p_l913_fad8ad5d81_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ec59414b10"
    if not _by_value:
        local_t2p_l911_219720eed0_3 = local_t2p_l911_219720eed0_3._value if not local_t2p_l911_219720eed0_3._state else local_t2p_l911_219720eed0_3.get()
        local_t2p_l912_0f23a44815_4 = local_t2p_l912_0f23a44815_4._value if not local_t2p_l912_0f23a44815_4._state else local_t2p_l912_0f23a44815_4.get()
        local_t2p_l913_fad8ad5d81_5 = local_t2p_l913_fad8ad5d81_5._value if not local_t2p_l913_fad8ad5d81_5._state else local_t2p_l913_fad8ad5d81_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec59414b10, unit_232313f05355, unit_51fda80c043a, unit_67ea2f6cc884, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec59414b10:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec59414b10 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l914_cc39e8f058_7 = value_7
        value_9 = local_t2p_l911_219720eed0_3
        local_t2p_l915_8f4ac80bf9_9 = value_9
        value_11 = local_t2p_l915_8f4ac80bf9_9
        value_12 = "write"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l916_39a91f0ae6_14 = value_14
        value_16 = local_t2p_l915_8f4ac80bf9_9
        value_17 = local_t2p_l916_39a91f0ae6_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l917_2f1829726b_18 = value_18
        value_20 = local_t2p_l917_2f1829726b_18
        value_21 = local_t2p_l915_8f4ac80bf9_9
        value_22 = local_t2p_l916_39a91f0ae6_14
        value_23 = "if (typeof "
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = local_t2p_l913_fad8ad5d81_5
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_25, True)
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_24, value_26, True)
        value_28 = " !== \"number\" || !Number.isFinite("
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
        value_30 = local_t2p_l913_fad8ad5d81_5
        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_30, True)
        value_32 = ")) return INVALID;"
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_31, value_33, True)
        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_29, value_34, True)
        value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_27, value_35, True)
        value_37 = _Cell(value_36)
        value_38 = _Vector([value_37], 1)
        local_t2p_l918_0317907e44_38 = _Cell(value_38)
        value_40 = local_t2p_l918_0317907e44_38
        value_41 = value_40
        value_42 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_41, True)
        value_43 = value_42
        value_44 = local_t2p_l914_cc39e8f058_7
        value_45 = local_t2p_l912_0f23a44815_4
        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_45, "_zod", True)
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_46, "def", True)
        value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_44, value_47, True)
        value_49 = local_t2p_l914_cc39e8f058_7
        value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49, True)
        value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_50, "check", True)
        value_52 = "number_format"
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
        value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_51, value_53, True)
        value_55 = value_54
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
        local_t2p_l919_656cf0cafa_56 = value_56
        value_58 = local_t2p_l919_656cf0cafa_56
        value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_58, True)
        if value_59:
            value_61 = local_t2p_l914_cc39e8f058_7
            value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_61, True)
            value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_62, "format", True)
            value_60 = value_63
        else:
            value_64 = local_t2p_l919_656cf0cafa_56
            value_60 = value_64
        value_65 = value_60
        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_65, True)
        if value_66:
            def value_67():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_6cea7a072a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_67()
                return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_6cea7a072a, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_6cea7a072a), (state, ))
            value_68 = value_67()
            value_69 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:20514", "generateNumberFormatCheck", 3.0, "function generateNumberFormatCheck(doc, def, accessor) {\n    const format = def.format;\n    switch (format) {\n        case \"safeint\":\n            doc.write(`if (!Number.isSafeInteger(${accessor})) return INVALID;`);\n            break;\n        case \"int32\":\n            doc.write(`if (!Number.isInteger(${accessor}) || ${accessor} < -2147483648 || ${accessor} > 2147483647) return INVALID;`);\n            break;\n        case \"uint32\":\n            doc.write(`if (!Number.isInteger(${accessor}) || ${accessor} < 0 || ${accessor} > 4294967295) return INVALID;`);\n            break;\n        case \"float32\":\n            // Float32 range per util.NUMBER_FORMAT_RANGES\n            doc.write(`if (!Number.isFinite(${accessor}) || ${accessor} < -3.4028234663852886e38 || ${accessor} > 3.4028234663852886e38) return INVALID;`);\n            break;\n        case \"float64\":\n            doc.write(`if (!Number.isFinite(${accessor})) return INVALID;`);\n            break;\n        default: {\n            void format;\n            throw new ZodCompileUnsupportedError(`number format ${format}`);\n        }\n    }\n}", True, True, value_68, True)
            value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_71 = local_t2p_l911_219720eed0_3
            value_72 = _Cell(value_71)
            value_73 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l920_69fd72e8f7_73 = value_73
            value_75 = local_t2p_l920_69fd72e8f7_73
            value_76 = local_t2p_l914_cc39e8f058_7
            value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76, True)
            value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, "format", True)
            value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_75, "format", value_78, True)
            value_80 = local_t2p_l920_69fd72e8f7_73
            value_81 = value_80
            value_82 = _Cell(value_81)
            value_83 = local_t2p_l913_fad8ad5d81_5
            value_84 = _Cell(value_83)
            value_85 = _Vector([value_72, value_82, value_84], 3)
            local_t2p_l921_7b8cf40a5a_85 = _Cell(value_85)
            value_87 = local_t2p_l921_7b8cf40a5a_85
            value_88 = value_87
            value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_69, value_70, value_88, "generateNumberFormatCheck", True, True)
        else:
            pass
        value_90 = local_t2p_l913_fad8ad5d81_5
        return value_90
        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_91
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ae67f61e6f = False
def fn____npm_cache_packages_e149b34141797f1bdf_ae67f61e6f(state, local_t2p_l2058_19d22b17ee_0, local_t2p_l2059_8a28fed5bd_1, local_t2p_l2060_27627d0809_2, local_t2p_l2061_8bd6a5e5f5_3, local_t2p_l2062_97c7cb64ef_4, local_t2p_l2063_eb7db15486_5, local_t2p_l2064_4787004fb5_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ae67f61e6f"
    if not _by_value:
        local_t2p_l2061_8bd6a5e5f5_3 = local_t2p_l2061_8bd6a5e5f5_3._value if not local_t2p_l2061_8bd6a5e5f5_3._state else local_t2p_l2061_8bd6a5e5f5_3.get()
        local_t2p_l2062_97c7cb64ef_4 = local_t2p_l2062_97c7cb64ef_4._value if not local_t2p_l2062_97c7cb64ef_4._state else local_t2p_l2062_97c7cb64ef_4.get()
        local_t2p_l2063_eb7db15486_5 = local_t2p_l2063_eb7db15486_5._value if not local_t2p_l2063_eb7db15486_5._state else local_t2p_l2063_eb7db15486_5.get()
        local_t2p_l2064_4787004fb5_6 = local_t2p_l2064_4787004fb5_6._value if not local_t2p_l2064_4787004fb5_6._state else local_t2p_l2064_4787004fb5_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ae67f61e6f, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8fa2f7a08b7e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b33c606c9e38, unit_d68edc6a040f, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ae67f61e6f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_9 as unit_8fa2f7a08b7e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_c as unit_d68edc6a040f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ae67f61e6f = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "def", False, True)
        local_t2p_l2065_f818bd569b_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "outputVar", False, True)
        local_t2p_l2066_d5a66c5a64_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "kVar", False, True)
        local_t2p_l2067_d8eca857ac_12 = value_12
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "valVar", False, True)
        local_t2p_l2068_5377bab668_14 = value_14
        value_16 = local_t2p_l2065_f818bd569b_8
        value_17 = local_t2p_l2063_eb7db15486_5
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "_zod", True)
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "def", True)
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_19, True)
        value_21 = local_t2p_l2061_8bd6a5e5f5_3
        local_t2p_l2069_8a3b829e20_21 = value_21
        value_23 = local_t2p_l2069_8a3b829e20_21
        value_24 = "write"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_23, value_25, True)
        local_t2p_l2070_dfad6d69bb_26 = value_26
        value_28 = local_t2p_l2069_8a3b829e20_21
        value_29 = local_t2p_l2070_dfad6d69bb_26
        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_28, value_29, True)
        local_t2p_l2071_b6da5a1728_30 = value_30
        value_32 = local_t2p_l2071_b6da5a1728_30
        value_33 = local_t2p_l2069_8a3b829e20_21
        value_34 = local_t2p_l2070_dfad6d69bb_26
        value_35 = "if (!("
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
        value_37 = local_t2p_l2064_4787004fb5_6
        value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_37, True)
        value_39 = " instanceof Map)) return INVALID;"
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
        value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_38, value_40, True)
        value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_36, value_41, True)
        value_43 = _Cell(value_42)
        value_44 = _Vector([value_43], 1)
        local_t2p_l2072_1a51a01082_44 = _Cell(value_44)
        value_46 = local_t2p_l2072_1a51a01082_44
        value_47 = value_46
        value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_32, value_33, value_34, value_47, True)
        value_49 = value_48
        def value_50():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_142463df74(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_50()
            return _Function(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_142463df74, invoke, clone, state._function_code(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_142463df74), (state, ))
        value_51 = value_50()
        value_52 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:57091", "generateSizeGate", 3.0, "function generateSizeGate(doc, schema, size) {\n    for (const [max, check] of util.sizeCaps(schema._zod.def.checks)) {\n        doc.write(`if (${size} > ${numericOperand(max, check._zod.def.check)}) return INVALID;`);\n    }\n}", True, True, value_51, True)
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_54 = local_t2p_l2061_8bd6a5e5f5_3
        value_55 = _Cell(value_54)
        value_56 = local_t2p_l2063_eb7db15486_5
        value_57 = _Cell(value_56)
        value_58 = ""
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
        value_60 = local_t2p_l2064_4787004fb5_6
        value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_60, True)
        value_62 = ".size"
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
        value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_61, value_63, True)
        value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_59, value_64, True)
        value_66 = _Cell(value_65)
        value_67 = _Vector([value_55, value_57, value_66], 3)
        local_t2p_l2073_d9ae32f1cd_67 = _Cell(value_67)
        value_69 = local_t2p_l2073_d9ae32f1cd_67
        value_70 = value_69
        value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_52, value_53, value_70, "generateSizeGate", True, True)
        value_72 = local_t2p_l2066_d5a66c5a64_10
        def value_73():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_73()
            return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
        value_74 = value_73()
        value_75 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_74, True)
        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_77 = local_t2p_l2062_97c7cb64ef_4
        value_78 = _Cell(value_77)
        value_79 = _Vector([value_78], 1)
        local_t2p_l2074_aa09c032c7_79 = _Cell(value_79)
        value_81 = local_t2p_l2074_aa09c032c7_79
        value_82 = value_81
        value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_75, value_76, value_82, "newVar", True, True)
        value_84 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_72, value_83, True)
        value_85 = local_t2p_l2067_d8eca857ac_12
        def value_86():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_86()
            return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
        value_87 = value_86()
        value_88 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_87, True)
        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_90 = local_t2p_l2062_97c7cb64ef_4
        value_91 = _Cell(value_90)
        value_92 = _Vector([value_91], 1)
        local_t2p_l2075_a1551d4a7a_92 = _Cell(value_92)
        value_94 = local_t2p_l2075_a1551d4a7a_92
        value_95 = value_94
        value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_88, value_89, value_95, "newVar", True, True)
        value_97 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_85, value_96, True)
        value_98 = local_t2p_l2068_5377bab668_14
        def value_99():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_99()
            return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
        value_100 = value_99()
        value_101 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852", "newVar", 1.0, "function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}", True, True, value_100, True)
        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_103 = local_t2p_l2062_97c7cb64ef_4
        value_104 = _Cell(value_103)
        value_105 = _Vector([value_104], 1)
        local_t2p_l2076_9111a9729a_105 = _Cell(value_105)
        value_107 = local_t2p_l2076_9111a9729a_105
        value_108 = value_107
        value_109 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_101, value_102, value_108, "newVar", True, True)
        value_110 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_98, value_109, True)
        value_111 = local_t2p_l2061_8bd6a5e5f5_3
        local_t2p_l2077_098d73c45b_111 = value_111
        value_113 = local_t2p_l2077_098d73c45b_111
        value_114 = "write"
        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
        value_116 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_113, value_115, True)
        local_t2p_l2078_8b5896a18e_116 = value_116
        value_118 = local_t2p_l2077_098d73c45b_111
        value_119 = local_t2p_l2078_8b5896a18e_116
        value_120 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_118, value_119, True)
        local_t2p_l2079_8512047026_120 = value_120
        value_122 = local_t2p_l2079_8512047026_120
        value_123 = local_t2p_l2077_098d73c45b_111
        value_124 = local_t2p_l2078_8b5896a18e_116
        value_125 = "const "
        value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_125,))
        value_127 = local_t2p_l2066_d5a66c5a64_10
        value_128 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_127, True)
        value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_128, True)
        value_130 = " = new Map();"
        value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_130,))
        value_132 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_129, value_131, True)
        value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_126, value_132, True)
        value_134 = _Cell(value_133)
        value_135 = _Vector([value_134], 1)
        local_t2p_l2080_34b6c3a29c_135 = _Cell(value_135)
        value_137 = local_t2p_l2080_34b6c3a29c_135
        value_138 = value_137
        value_139 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_122, value_123, value_124, value_138, True)
        value_140 = value_139
        value_141 = local_t2p_l2061_8bd6a5e5f5_3
        local_t2p_l2081_91e746e817_141 = value_141
        value_143 = local_t2p_l2081_91e746e817_141
        value_144 = "write"
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_144,))
        value_146 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_143, value_145, True)
        local_t2p_l2082_b133ec412f_146 = value_146
        value_148 = local_t2p_l2081_91e746e817_141
        value_149 = local_t2p_l2082_b133ec412f_146
        value_150 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_148, value_149, True)
        local_t2p_l2083_eb28528119_150 = value_150
        value_152 = local_t2p_l2083_eb28528119_150
        value_153 = local_t2p_l2081_91e746e817_141
        value_154 = local_t2p_l2082_b133ec412f_146
        value_155 = "for (const ["
        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_155,))
        value_157 = local_t2p_l2067_d8eca857ac_12
        value_158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_157, True)
        value_159 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_158, True)
        value_160 = ", "
        value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_160,))
        value_162 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_159, value_161, True)
        value_163 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_156, value_162, True)
        value_164 = local_t2p_l2068_5377bab668_14
        value_165 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_164, True)
        value_166 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_165, True)
        value_167 = "] of "
        value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_167,))
        value_169 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_166, value_168, True)
        value_170 = local_t2p_l2064_4787004fb5_6
        value_171 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_170, True)
        value_172 = ") {"
        value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_172,))
        value_174 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_171, value_173, True)
        value_175 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_169, value_174, True)
        value_176 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_163, value_175, True)
        value_177 = _Cell(value_176)
        value_178 = _Vector([value_177], 1)
        local_t2p_l2084_d8c24e59da_178 = _Cell(value_178)
        value_180 = local_t2p_l2084_d8c24e59da_178
        value_181 = value_180
        value_182 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_152, value_153, value_154, value_181, True)
        value_183 = value_182
        value_184 = local_t2p_l2061_8bd6a5e5f5_3
        local_t2p_l2085_1636a98ccb_184 = value_184
        value_186 = local_t2p_l2085_1636a98ccb_184
        value_187 = "indented"
        value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_187,))
        value_189 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_186, value_188, True)
        local_t2p_l2086_1afdb1e639_189 = value_189
        value_191 = local_t2p_l2085_1636a98ccb_184
        value_192 = local_t2p_l2086_1afdb1e639_189
        value_193 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_191, value_192, True)
        local_t2p_l2087_7ab6240dc0_193 = value_193
        value_195 = local_t2p_l2087_7ab6240dc0_193
        value_196 = local_t2p_l2085_1636a98ccb_184
        value_197 = local_t2p_l2086_1afdb1e639_189
        value_198 = local_t2p_l2062_97c7cb64ef_4
        value_199 = _Cell(value_198)
        value_200 = local_t2p_l2065_f818bd569b_8
        value_201 = _Cell(value_200)
        value_202 = local_t2p_l2066_d5a66c5a64_10
        value_203 = _Cell(value_202)
        value_204 = local_t2p_l2067_d8eca857ac_12
        value_205 = _Cell(value_204)
        value_206 = local_t2p_l2068_5377bab668_14
        value_207 = _Cell(value_206)
        def value_208(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5, argument6, argument7, argument8):
                return unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_a518184216(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
            def clone():
                value_209 = capture0._value if not capture0._state else capture0.get()
                value_210 = _storage._copy_e18b50ad06c684(value_209, True)
                value_211 = _Cell(value_210)
                value_212 = capture1._value if not capture1._state else capture1.get()
                value_213 = _Cell(value_212)
                value_214 = capture2._value if not capture2._state else capture2.get()
                value_215 = _Cell(value_214)
                value_216 = capture3._value if not capture3._state else capture3.get()
                value_217 = _Cell(value_216)
                value_218 = capture4._value if not capture4._state else capture4.get()
                value_219 = _Cell(value_218)
                return value_208(value_211, value_213, value_215, value_217, value_219)
            return _Function(unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_a518184216, invoke, clone, state._function_code(unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_a518184216), (state, capture0, capture1, capture2, capture3, capture4,))
        value_220 = value_208(value_199, value_201, value_203, value_205, value_207)
        value_221 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(d) => {\n        const keyOutput = generateCheck(d, ctx, def.keyType, kVar);\n        const valOutput = generateCheck(d, ctx, def.valueType, valVar);\n        d.write(`${outputVar}.set(${keyOutput}, ${valOutput});`);\n    }", False, True, value_220, True)
        value_222 = _Cell(value_221)
        value_223 = _Vector([value_222], 1)
        local_t2p_l2088_c9c74dd12a_223 = _Cell(value_223)
        value_225 = local_t2p_l2088_c9c74dd12a_223
        value_226 = value_225
        value_227 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_195, value_196, value_197, value_226, True)
        value_228 = value_227
        value_229 = local_t2p_l2061_8bd6a5e5f5_3
        local_t2p_l2089_45b0b1a2e8_229 = value_229
        value_231 = local_t2p_l2089_45b0b1a2e8_229
        value_232 = "write"
        value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_232,))
        value_234 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_231, value_233, True)
        local_t2p_l2090_40d09093cb_234 = value_234
        value_236 = local_t2p_l2089_45b0b1a2e8_229
        value_237 = local_t2p_l2090_40d09093cb_234
        value_238 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_236, value_237, True)
        local_t2p_l2091_43a546c83e_238 = value_238
        value_240 = local_t2p_l2091_43a546c83e_238
        value_241 = local_t2p_l2089_45b0b1a2e8_229
        value_242 = local_t2p_l2090_40d09093cb_234
        value_243 = "}"
        value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_243,))
        value_245 = _Cell(value_244)
        value_246 = _Vector([value_245], 1)
        local_t2p_l2092_76ee652a21_246 = _Cell(value_246)
        value_248 = local_t2p_l2092_76ee652a21_246
        value_249 = value_248
        value_250 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_240, value_241, value_242, value_249, True)
        value_251 = value_250
        value_252 = local_t2p_l2066_d5a66c5a64_10
        value_253 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_252, True)
        return value_253
        value_254 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_254
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4846a223aa = False
def fn____npm_cache_packages_e149b34141797f1bdf_4846a223aa(state, local_t2p_l2408_d4fd08d81c_0, local_t2p_l2409_3809eed3a7_1, local_t2p_l2410_073e2042a6_2, local_t2p_l2411_6b69dab564_3, local_t2p_l2412_688feffcb4_4, local_t2p_l2413_9752f6d49a_5, local_t2p_l2414_3b0b36a685_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4846a223aa"
    if not _by_value:
        local_t2p_l2408_d4fd08d81c_0 = local_t2p_l2408_d4fd08d81c_0._value if not local_t2p_l2408_d4fd08d81c_0._state else local_t2p_l2408_d4fd08d81c_0.get()
        local_t2p_l2409_3809eed3a7_1 = local_t2p_l2409_3809eed3a7_1._value if not local_t2p_l2409_3809eed3a7_1._state else local_t2p_l2409_3809eed3a7_1.get()
        local_t2p_l2413_9752f6d49a_5 = local_t2p_l2413_9752f6d49a_5._value if not local_t2p_l2413_9752f6d49a_5._state else local_t2p_l2413_9752f6d49a_5.get()
        local_t2p_l2414_3b0b36a685_6 = local_t2p_l2414_3b0b36a685_6._value if not local_t2p_l2414_3b0b36a685_6._state else local_t2p_l2414_3b0b36a685_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4846a223aa, unit_2fd2b32da27f, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_8b34cb6ffd73, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4846a223aa:
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4846a223aa = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "out", False, True)
        local_t2p_l2415_94af04defd_8 = value_8
        value_10 = local_t2p_l2414_3b0b36a685_6
        local_t2p_l2416_b193d931da_10 = value_10
        value_12 = local_t2p_l2416_b193d931da_10
        value_13 = value_12.tag
        value_14 = value_13 == 0
        value_15 = value_14
        if not value_14:
            value_16 = local_t2p_l2416_b193d931da_10
            value_17 = value_16.tag
            value_18 = value_17 == 1
            value_15 = value_18
        if value_15:
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_19 = value_20
        else:
            value_21 = local_t2p_l2416_b193d931da_10
            value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "async", True)
            value_19 = value_22
        value_23 = value_19
        local_t2p_l2417_81cac4db57_23 = _Cell(value_23)
        while True:
            value_25 = True
            if not value_25:
                break
            try:
                value_26 = local_t2p_l2417_81cac4db57_23._value if not local_t2p_l2417_81cac4db57_23._state else local_t2p_l2417_81cac4db57_23.get()
                value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
                value_28 = not (value_27)
                if value_28:
                    value_29 = local_t2p_l2414_3b0b36a685_6
                    local_t2p_l2418_b1236133c1_29 = value_29
                    value_31 = local_t2p_l2418_b1236133c1_29
                    value_32 = value_31.tag
                    value_33 = value_32 == 0
                    value_34 = value_33
                    if not value_33:
                        value_35 = local_t2p_l2418_b1236133c1_29
                        value_36 = value_35.tag
                        value_37 = value_36 == 1
                        value_34 = value_37
                    if value_34:
                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_38 = value_39
                    else:
                        value_40 = local_t2p_l2418_b1236133c1_29
                        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_40, "direction", True)
                        value_38 = value_41
                    value_42 = value_38
                    value_43 = "backward"
                    value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                    value_45 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_42, value_44, True)
                    value_46 = value_45
                    value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_46,))
                    local_t2p_l2417_81cac4db57_23._value = value_47
                    local_t2p_l2417_81cac4db57_23._state = 0
                else:
                    raise _Break()
                value_48 = local_t2p_l2417_81cac4db57_23._value if not local_t2p_l2417_81cac4db57_23._state else local_t2p_l2417_81cac4db57_23.get()
                value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_48, True)
                value_50 = not (value_49)
                if value_50:
                    value_51 = local_t2p_l2414_3b0b36a685_6
                    local_t2p_l2419_b020fd77bd_51 = value_51
                    value_53 = local_t2p_l2419_b020fd77bd_51
                    value_54 = value_53.tag
                    value_55 = value_54 == 0
                    value_56 = value_55
                    if not value_55:
                        value_57 = local_t2p_l2419_b020fd77bd_51
                        value_58 = value_57.tag
                        value_59 = value_58 == 1
                        value_56 = value_59
                    if value_56:
                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_60 = value_61
                    else:
                        value_62 = local_t2p_l2419_b020fd77bd_51
                        value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_62, "skipChecks", True)
                        value_60 = value_63
                    value_64 = value_60
                    local_t2p_l2417_81cac4db57_23._value = value_64
                    local_t2p_l2417_81cac4db57_23._state = 0
                else:
                    raise _Break()
                value_65 = local_t2p_l2417_81cac4db57_23._value if not local_t2p_l2417_81cac4db57_23._state else local_t2p_l2417_81cac4db57_23.get()
                value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_65, True)
                value_67 = not (value_66)
                if value_67:
                    value_68 = local_t2p_l2414_3b0b36a685_6
                    local_t2p_l2420_5f8d40f5de_68 = value_68
                    value_70 = local_t2p_l2420_5f8d40f5de_68
                    value_71 = value_70.tag
                    value_72 = value_71 == 0
                    value_73 = value_72
                    if not value_72:
                        value_74 = local_t2p_l2420_5f8d40f5de_68
                        value_75 = value_74.tag
                        value_76 = value_75 == 1
                        value_73 = value_76
                    if value_73:
                        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_77 = value_78
                    else:
                        value_79 = local_t2p_l2420_5f8d40f5de_68
                        value_80 = state.global____npm_cache_packages_e149b34141797f1bdf_0652280c1c
                        value_80 = value_80._value if not value_80._state else value_80.get()
                        value_81 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_80, "FALLBACK_FLAG", True)
                        value_82 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_79, value_81, True)
                        value_77 = value_82
                    value_83 = value_77
                    local_t2p_l2417_81cac4db57_23._value = value_83
                    local_t2p_l2417_81cac4db57_23._state = 0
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
        value_84 = local_t2p_l2417_81cac4db57_23._value if not local_t2p_l2417_81cac4db57_23._state else local_t2p_l2417_81cac4db57_23.get()
        value_85 = value_84
        value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_85, True)
        if value_86:
            value_87 = local_t2p_l2409_3809eed3a7_1
            value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_87, True)
            value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_90 = local_t2p_l2413_9752f6d49a_5
            value_91 = _Cell(value_90)
            value_92 = local_t2p_l2414_3b0b36a685_6
            value_93 = _Cell(value_92)
            value_94 = _Vector([value_91, value_93], 2)
            local_t2p_l2421_01107d367e_94 = _Cell(value_94)
            value_96 = local_t2p_l2421_01107d367e_94
            value_97 = value_96
            value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_88, value_89, value_97, "originalRun", True, True)
            return value_98
        else:
            pass
        value_99 = local_t2p_l2414_3b0b36a685_6
        local_t2p_l2422_d11a2ed80d_99 = value_99
        value_101 = local_t2p_l2422_d11a2ed80d_99
        value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_101, True)
        if value_102:
            value_104 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec
            value_104 = value_104._value if not value_104._state else value_104.get()
            value_105 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_104, "isBackEdge", "isBackEdge", True)
            value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_107 = local_t2p_l2414_3b0b36a685_6
            value_108 = _Cell(value_107)
            value_109 = local_t2p_l2413_9752f6d49a_5
            value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_109, "value", True)
            value_111 = _Cell(value_110)
            value_112 = _Vector([value_108, value_111], 2)
            local_t2p_l2423_81d544b1c5_112 = _Cell(value_112)
            value_114 = local_t2p_l2423_81d544b1c5_112
            value_115 = value_114
            value_116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_105, value_106, value_115, "isBackEdge", True, True)
            value_103 = value_116
        else:
            value_117 = local_t2p_l2422_d11a2ed80d_99
            value_103 = value_117
        value_118 = value_103
        value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_118, True)
        if value_119:
            value_120 = local_t2p_l2409_3809eed3a7_1
            value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120, True)
            value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_123 = local_t2p_l2413_9752f6d49a_5
            value_124 = _Cell(value_123)
            value_125 = local_t2p_l2414_3b0b36a685_6
            value_126 = _Cell(value_125)
            value_127 = _Vector([value_124, value_126], 2)
            local_t2p_l2424_712b84b5cb_127 = _Cell(value_127)
            value_129 = local_t2p_l2424_712b84b5cb_127
            value_130 = value_129
            value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_121, value_122, value_130, "originalRun", True, True)
            return value_131
        else:
            pass
        value_132 = local_t2p_l2415_94af04defd_8
        value_133 = local_t2p_l2408_d4fd08d81c_0
        value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_135 = local_t2p_l2413_9752f6d49a_5
        value_136 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_135, "value", True)
        value_137 = _Cell(value_136)
        value_138 = _Vector([value_137], 1)
        local_t2p_l2425_df8ff3e925_138 = _Cell(value_138)
        value_140 = local_t2p_l2425_df8ff3e925_138
        value_141 = value_140
        value_142 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_133, value_134, value_141, "parser", True, True)
        value_143 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_132, value_142, True)
        value_144 = local_t2p_l2415_94af04defd_8
        value_145 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_144, True)
        value_146 = state.global____npm_cache_packages_e149b34141797f1bdf_0f80d51e97
        value_146 = value_146._value if not value_146._state else value_146.get()
        value_147 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_146, "INVALID", True)
        value_148 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_145, value_147, True)
        value_149 = not (value_148)
        value_150 = value_149
        value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_150,))
        value_152 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_151, True)
        if value_152:
            value_153 = local_t2p_l2413_9752f6d49a_5
            local_t2p_l2426_d559016a14_153 = value_153
            value_155 = "value"
            value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_155,))
            local_t2p_l2427_473be28c5c_156 = value_156
            value_158 = local_t2p_l2415_94af04defd_8
            value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158, True)
            local_t2p_l2428_80b17c7690_159 = value_159
            value_161 = local_t2p_l2426_d559016a14_153
            value_162 = local_t2p_l2427_473be28c5c_156
            value_163 = local_t2p_l2428_80b17c7690_159
            value_164 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_161, value_162, value_163, True, True)
            value_165 = local_t2p_l2428_80b17c7690_159
            value_166 = value_165
            value_167 = value_166
            value_168 = local_t2p_l2413_9752f6d49a_5
            return value_168
        else:
            pass
        value_169 = local_t2p_l2414_3b0b36a685_6
        value_170 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_169, True)
        if value_170:
            value_171 = local_t2p_l2414_3b0b36a685_6
            local_t2p_l2429_f0a598bf9f_171 = value_171
            value_173 = state.global____npm_cache_packages_e149b34141797f1bdf_0652280c1c
            value_173 = value_173._value if not value_173._state else value_173.get()
            value_174 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_173, "FALLBACK_FLAG", True)
            local_t2p_l2430_32489bd4f0_174 = value_174
            value_176 = True
            value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_176,))
            local_t2p_l2431_5391f508e6_177 = value_177
            value_179 = local_t2p_l2429_f0a598bf9f_171
            value_180 = local_t2p_l2430_32489bd4f0_174
            value_181 = local_t2p_l2431_5391f508e6_177
            value_182 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_179, value_180, value_181, True, True)
            value_183 = local_t2p_l2431_5391f508e6_177
            value_184 = value_183
            value_185 = value_184
        else:
            pass
        value_186 = local_t2p_l2409_3809eed3a7_1
        value_187 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_186, True)
        value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_189 = local_t2p_l2413_9752f6d49a_5
        value_190 = _Cell(value_189)
        value_191 = local_t2p_l2414_3b0b36a685_6
        value_192 = _Cell(value_191)
        value_193 = _Vector([value_190, value_192], 2)
        local_t2p_l2432_aefe558300_193 = _Cell(value_193)
        value_195 = local_t2p_l2432_aefe558300_193
        value_196 = value_195
        value_197 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_187, value_188, value_196, "originalRun", True, True)
        return value_197
        value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_198
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f04bd33750 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f04bd33750(state, local_t2p_l2484_685fbd6362_0, local_t2p_l2485_7e5f9709db_1, local_t2p_l2486_f5e8b2ce39_2, local_t2p_l2487_86a6c07906_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f04bd33750"
    if not _by_value:
        local_t2p_l2484_685fbd6362_0 = local_t2p_l2484_685fbd6362_0._value if not local_t2p_l2484_685fbd6362_0._state else local_t2p_l2484_685fbd6362_0.get()
        local_t2p_l2485_7e5f9709db_1 = local_t2p_l2485_7e5f9709db_1._value if not local_t2p_l2485_7e5f9709db_1._state else local_t2p_l2485_7e5f9709db_1.get()
        local_t2p_l2487_86a6c07906_3 = local_t2p_l2487_86a6c07906_3._value if not local_t2p_l2487_86a6c07906_3._state else local_t2p_l2487_86a6c07906_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f04bd33750, unit_51fda80c043a, unit_d68edc6a040f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f04bd33750:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_c as unit_d68edc6a040f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f04bd33750 = True
    try:
        value_5 = local_t2p_l2485_7e5f9709db_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2487_86a6c07906_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2484_685fbd6362_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2487_86a6c07906_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2487_86a6c07906_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2487_86a6c07906_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l2487_86a6c07906_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_30267298c5(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7089797e74 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7089797e74(state, local_t2p_l2520_16dbdfcc6a_0, local_t2p_l2521_f60809a409_1, local_t2p_l2522_df9b567791_2, local_t2p_l2523_477ecb10a0_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7089797e74"
    if not _by_value:
        local_t2p_l2520_16dbdfcc6a_0 = local_t2p_l2520_16dbdfcc6a_0._value if not local_t2p_l2520_16dbdfcc6a_0._state else local_t2p_l2520_16dbdfcc6a_0.get()
        local_t2p_l2521_f60809a409_1 = local_t2p_l2521_f60809a409_1._value if not local_t2p_l2521_f60809a409_1._state else local_t2p_l2521_f60809a409_1.get()
        local_t2p_l2523_477ecb10a0_3 = local_t2p_l2523_477ecb10a0_3._value if not local_t2p_l2523_477ecb10a0_3._state else local_t2p_l2523_477ecb10a0_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7089797e74, unit_51fda80c043a, unit_b33c606c9e38
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7089797e74:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7089797e74 = True
    try:
        value_5 = local_t2p_l2521_f60809a409_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2523_477ecb10a0_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2520_16dbdfcc6a_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2523_477ecb10a0_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2523_477ecb10a0_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2523_477ecb10a0_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l2523_477ecb10a0_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = local_t2p_l2523_477ecb10a0_3
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 4.0, True)
        value_21 = unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_099ee375b9(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_36ccff0656 = False
def fn____npm_cache_packages_e149b34141797f1bdf_36ccff0656(state, local_t2p_l2524_9910aa2a64_0, local_t2p_l2525_1a196fdb1e_1, local_t2p_l2526_f13d5c309f_2, local_t2p_l2527_17ad3f677e_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_36ccff0656"
    if not _by_value:
        local_t2p_l2524_9910aa2a64_0 = local_t2p_l2524_9910aa2a64_0._value if not local_t2p_l2524_9910aa2a64_0._state else local_t2p_l2524_9910aa2a64_0.get()
        local_t2p_l2525_1a196fdb1e_1 = local_t2p_l2525_1a196fdb1e_1._value if not local_t2p_l2525_1a196fdb1e_1._state else local_t2p_l2525_1a196fdb1e_1.get()
        local_t2p_l2527_17ad3f677e_3 = local_t2p_l2527_17ad3f677e_3._value if not local_t2p_l2527_17ad3f677e_3._state else local_t2p_l2527_17ad3f677e_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_36ccff0656, unit_00ad6fb9aff2, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_36ccff0656:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_f as unit_00ad6fb9aff2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_36ccff0656 = True
    try:
        value_5 = local_t2p_l2525_1a196fdb1e_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2527_17ad3f677e_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2524_9910aa2a64_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2527_17ad3f677e_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2527_17ad3f677e_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_2a2d810b05(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0a6d8b604f = False
def fn____npm_cache_packages_e149b34141797f1bdf_0a6d8b604f(state, local_t2p_l2540_b2f77fab54_0, local_t2p_l2541_83c3150047_1, local_t2p_l2542_315eb7567c_2, local_t2p_l2543_a58e259603_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0a6d8b604f"
    if not _by_value:
        local_t2p_l2540_b2f77fab54_0 = local_t2p_l2540_b2f77fab54_0._value if not local_t2p_l2540_b2f77fab54_0._state else local_t2p_l2540_b2f77fab54_0.get()
        local_t2p_l2541_83c3150047_1 = local_t2p_l2541_83c3150047_1._value if not local_t2p_l2541_83c3150047_1._state else local_t2p_l2541_83c3150047_1.get()
        local_t2p_l2543_a58e259603_3 = local_t2p_l2543_a58e259603_3._value if not local_t2p_l2543_a58e259603_3._state else local_t2p_l2543_a58e259603_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a6d8b604f, unit_51fda80c043a, unit_e96060603661
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a6d8b604f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_8 as unit_e96060603661
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a6d8b604f = True
    try:
        value_5 = local_t2p_l2541_83c3150047_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2543_a58e259603_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2540_b2f77fab54_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2543_a58e259603_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2543_a58e259603_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2543_a58e259603_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l2543_a58e259603_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_e45ac7a498(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_014d640ced = False
def fn____npm_cache_packages_e149b34141797f1bdf_014d640ced(state, local_t2p_l2600_2d595c7e9d_0, local_t2p_l2601_3d6a60b0eb_1, local_t2p_l2602_68ee85f8b3_2, local_t2p_l2603_084089738a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_014d640ced"
    if not _by_value:
        local_t2p_l2600_2d595c7e9d_0 = local_t2p_l2600_2d595c7e9d_0._value if not local_t2p_l2600_2d595c7e9d_0._state else local_t2p_l2600_2d595c7e9d_0.get()
        local_t2p_l2601_3d6a60b0eb_1 = local_t2p_l2601_3d6a60b0eb_1._value if not local_t2p_l2601_3d6a60b0eb_1._state else local_t2p_l2601_3d6a60b0eb_1.get()
        local_t2p_l2603_084089738a_3 = local_t2p_l2603_084089738a_3._value if not local_t2p_l2603_084089738a_3._state else local_t2p_l2603_084089738a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_014d640ced, unit_51fda80c043a, unit_932fa0dc201b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_014d640ced:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_014d640ced = True
    try:
        value_5 = local_t2p_l2601_3d6a60b0eb_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2603_084089738a_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2600_2d595c7e9d_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2603_084089738a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2603_084089738a_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2603_084089738a_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l2603_084089738a_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_8a8341325c(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d6288fc631 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d6288fc631(state, local_t2p_l2660_ddefda8e71_0, local_t2p_l2661_654e6cf3ca_1, local_t2p_l2662_8ee177aea1_2, local_t2p_l2663_5073f6205c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d6288fc631"
    if not _by_value:
        local_t2p_l2660_ddefda8e71_0 = local_t2p_l2660_ddefda8e71_0._value if not local_t2p_l2660_ddefda8e71_0._state else local_t2p_l2660_ddefda8e71_0.get()
        local_t2p_l2661_654e6cf3ca_1 = local_t2p_l2661_654e6cf3ca_1._value if not local_t2p_l2661_654e6cf3ca_1._state else local_t2p_l2661_654e6cf3ca_1.get()
        local_t2p_l2663_5073f6205c_3 = local_t2p_l2663_5073f6205c_3._value if not local_t2p_l2663_5073f6205c_3._state else local_t2p_l2663_5073f6205c_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6288fc631, unit_3096248fcb8f, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6288fc631:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_5 as unit_3096248fcb8f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6288fc631 = True
    try:
        value_5 = local_t2p_l2661_654e6cf3ca_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2663_5073f6205c_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2660_ddefda8e71_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2663_5073f6205c_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2663_5073f6205c_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l2663_5073f6205c_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l2663_5073f6205c_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = local_t2p_l2663_5073f6205c_3
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 4.0, True)
        value_21 = unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_e7f23f4975(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a8166305be = False
def fn____npm_cache_packages_e149b34141797f1bdf_a8166305be(state, local_t2p_l2688_9dd6769180_0, local_t2p_l2689_4888c41ba6_1, local_t2p_l2690_7126d51fa9_2, local_t2p_l2691_ee8c6adba1_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a8166305be"
    if not _by_value:
        local_t2p_l2688_9dd6769180_0 = local_t2p_l2688_9dd6769180_0._value if not local_t2p_l2688_9dd6769180_0._state else local_t2p_l2688_9dd6769180_0.get()
        local_t2p_l2689_4888c41ba6_1 = local_t2p_l2689_4888c41ba6_1._value if not local_t2p_l2689_4888c41ba6_1._state else local_t2p_l2689_4888c41ba6_1.get()
        local_t2p_l2691_ee8c6adba1_3 = local_t2p_l2691_ee8c6adba1_3._value if not local_t2p_l2691_ee8c6adba1_3._state else local_t2p_l2691_ee8c6adba1_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a8166305be, unit_51fda80c043a, unit_d68edc6a040f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a8166305be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_c as unit_d68edc6a040f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a8166305be = True
    try:
        value_5 = local_t2p_l2689_4888c41ba6_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2691_ee8c6adba1_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2688_9dd6769180_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2691_ee8c6adba1_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2691_ee8c6adba1_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_85119a8bca(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cd20ef97ea = False
def fn____npm_cache_packages_e149b34141797f1bdf_cd20ef97ea(state, local_t2p_l3110_03467bd73a_0, local_t2p_l3111_24f8cf993e_1, local_t2p_l3112_0f9e52150b_2, local_t2p_l3113_ef9a7a62f9_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cd20ef97ea"
    if not _by_value:
        local_t2p_l3110_03467bd73a_0 = local_t2p_l3110_03467bd73a_0._value if not local_t2p_l3110_03467bd73a_0._state else local_t2p_l3110_03467bd73a_0.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd20ef97ea, unit_a3f5c78ce292
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd20ef97ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd20ef97ea = True
    try:
        value_5 = local_t2p_l3110_03467bd73a_0
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "_zod", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "def", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "defaultValue", True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_32111be213 = False
def fn____npm_cache_packages_e149b34141797f1bdf_32111be213(state, local_t2p_l3130_8f4c83a7d4_0, local_t2p_l3131_e1b3bfe0e1_1, local_t2p_l3132_f69f176201_2, local_t2p_l3133_a75fd1c092_3, local_t2p_l3134_42be3cc762_4, local_t2p_l3135_f26e03e406_5, local_t2p_l3136_f0667162d2_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_32111be213"
    if not _by_value:
        local_t2p_l3130_8f4c83a7d4_0 = local_t2p_l3130_8f4c83a7d4_0._value if not local_t2p_l3130_8f4c83a7d4_0._state else local_t2p_l3130_8f4c83a7d4_0.get()
        local_t2p_l3131_e1b3bfe0e1_1 = local_t2p_l3131_e1b3bfe0e1_1._value if not local_t2p_l3131_e1b3bfe0e1_1._state else local_t2p_l3131_e1b3bfe0e1_1.get()
        local_t2p_l3132_f69f176201_2 = local_t2p_l3132_f69f176201_2._value if not local_t2p_l3132_f69f176201_2._state else local_t2p_l3132_f69f176201_2.get()
        local_t2p_l3133_a75fd1c092_3 = local_t2p_l3133_a75fd1c092_3._value if not local_t2p_l3133_a75fd1c092_3._state else local_t2p_l3133_a75fd1c092_3.get()
        local_t2p_l3134_42be3cc762_4 = local_t2p_l3134_42be3cc762_4._value if not local_t2p_l3134_42be3cc762_4._state else local_t2p_l3134_42be3cc762_4.get()
        local_t2p_l3136_f0667162d2_6 = local_t2p_l3136_f0667162d2_6._value if not local_t2p_l3136_f0667162d2_6._state else local_t2p_l3136_f0667162d2_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_32111be213, unit_00ad6fb9aff2, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_32111be213:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_f as unit_00ad6fb9aff2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_32111be213 = True
    try:
        value_8 = local_t2p_l3130_8f4c83a7d4_0
        value_9 = local_t2p_l3131_e1b3bfe0e1_1
        value_10 = local_t2p_l3132_f69f176201_2
        value_11 = local_t2p_l3136_f0667162d2_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l3133_a75fd1c092_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l3134_42be3cc762_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l3136_f0667162d2_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_33a52bcd21(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_23b7900bab = False
def fn____npm_cache_packages_e149b34141797f1bdf_23b7900bab(state, local_t2p_l3153_374439c096_0, local_t2p_l3154_7cdae9ef5a_1, local_t2p_l3155_6f830824e2_2, local_t2p_l3156_e573643a58_3, local_t2p_l3157_c341b06b76_4, local_t2p_l3158_8691571d4f_5, local_t2p_l3159_1899719eaf_6, local_t2p_l3160_2ef7bd4e38_7, local_t2p_l3161_8ef69239fd_8, local_t2p_l3162_cce26b36bb_9, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_23b7900bab"
    if not _by_value:
        local_t2p_l3153_374439c096_0 = local_t2p_l3153_374439c096_0._value if not local_t2p_l3153_374439c096_0._state else local_t2p_l3153_374439c096_0.get()
        local_t2p_l3154_7cdae9ef5a_1 = local_t2p_l3154_7cdae9ef5a_1._value if not local_t2p_l3154_7cdae9ef5a_1._state else local_t2p_l3154_7cdae9ef5a_1.get()
        local_t2p_l3155_6f830824e2_2 = local_t2p_l3155_6f830824e2_2._value if not local_t2p_l3155_6f830824e2_2._state else local_t2p_l3155_6f830824e2_2.get()
        local_t2p_l3156_e573643a58_3 = local_t2p_l3156_e573643a58_3._value if not local_t2p_l3156_e573643a58_3._state else local_t2p_l3156_e573643a58_3.get()
        local_t2p_l3157_c341b06b76_4 = local_t2p_l3157_c341b06b76_4._value if not local_t2p_l3157_c341b06b76_4._state else local_t2p_l3157_c341b06b76_4.get()
        local_t2p_l3158_8691571d4f_5 = local_t2p_l3158_8691571d4f_5._value if not local_t2p_l3158_8691571d4f_5._state else local_t2p_l3158_8691571d4f_5.get()
        local_t2p_l3159_1899719eaf_6 = local_t2p_l3159_1899719eaf_6._value if not local_t2p_l3159_1899719eaf_6._state else local_t2p_l3159_1899719eaf_6.get()
        local_t2p_l3160_2ef7bd4e38_7 = local_t2p_l3160_2ef7bd4e38_7._value if not local_t2p_l3160_2ef7bd4e38_7._state else local_t2p_l3160_2ef7bd4e38_7.get()
        local_t2p_l3162_cce26b36bb_9 = local_t2p_l3162_cce26b36bb_9._value if not local_t2p_l3162_cce26b36bb_9._state else local_t2p_l3162_cce26b36bb_9.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_23b7900bab, unit_51fda80c043a, unit_8fa2f7a08b7e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_23b7900bab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_9 as unit_8fa2f7a08b7e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_23b7900bab = True
    try:
        value_11 = local_t2p_l3153_374439c096_0
        value_12 = local_t2p_l3154_7cdae9ef5a_1
        value_13 = local_t2p_l3155_6f830824e2_2
        value_14 = local_t2p_l3156_e573643a58_3
        value_15 = local_t2p_l3157_c341b06b76_4
        value_16 = local_t2p_l3158_8691571d4f_5
        value_17 = local_t2p_l3162_cce26b36bb_9
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l3159_1899719eaf_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l3160_2ef7bd4e38_7
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l3162_cce26b36bb_9
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 0.0, True)
        value_25 = unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_1e88d89784(state, value_11, value_12, value_13, value_14, value_15, value_16, value_18, value_20, value_22, value_24, True)
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9058dfee3e = False
def fn____npm_cache_packages_e149b34141797f1bdf_9058dfee3e(state, local_t2p_l3326_d331f9726f_0, local_t2p_l3327_91aa1147b3_1, local_t2p_l3328_9ad2bfd0f0_2, local_t2p_l3329_6352c0c9cb_3, local_t2p_l3330_5e325d9e76_4, local_t2p_l3331_e95f03ea3f_5, local_t2p_l3332_52e6bf1c59_6, local_t2p_l3333_71fb1aca8e_7, local_t2p_l3334_6023e9d619_8, local_t2p_l3335_fc2ee58157_9, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9058dfee3e"
    if not _by_value:
        local_t2p_l3326_d331f9726f_0 = local_t2p_l3326_d331f9726f_0._value if not local_t2p_l3326_d331f9726f_0._state else local_t2p_l3326_d331f9726f_0.get()
        local_t2p_l3327_91aa1147b3_1 = local_t2p_l3327_91aa1147b3_1._value if not local_t2p_l3327_91aa1147b3_1._state else local_t2p_l3327_91aa1147b3_1.get()
        local_t2p_l3328_9ad2bfd0f0_2 = local_t2p_l3328_9ad2bfd0f0_2._value if not local_t2p_l3328_9ad2bfd0f0_2._state else local_t2p_l3328_9ad2bfd0f0_2.get()
        local_t2p_l3329_6352c0c9cb_3 = local_t2p_l3329_6352c0c9cb_3._value if not local_t2p_l3329_6352c0c9cb_3._state else local_t2p_l3329_6352c0c9cb_3.get()
        local_t2p_l3330_5e325d9e76_4 = local_t2p_l3330_5e325d9e76_4._value if not local_t2p_l3330_5e325d9e76_4._state else local_t2p_l3330_5e325d9e76_4.get()
        local_t2p_l3331_e95f03ea3f_5 = local_t2p_l3331_e95f03ea3f_5._value if not local_t2p_l3331_e95f03ea3f_5._state else local_t2p_l3331_e95f03ea3f_5.get()
        local_t2p_l3335_fc2ee58157_9 = local_t2p_l3335_fc2ee58157_9._value if not local_t2p_l3335_fc2ee58157_9._state else local_t2p_l3335_fc2ee58157_9.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9058dfee3e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_d8c8de904049, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9058dfee3e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9058dfee3e = True
    try:
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "elemOutput", False, True)
        local_t2p_l3336_39d487ea1c_11 = value_11
        value_13 = local_t2p_l3335_fc2ee58157_9
        local_t2p_l3337_33c6651242_13 = value_13
        value_15 = local_t2p_l3337_33c6651242_13
        value_16 = "write"
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_15, value_17, True)
        local_t2p_l3338_42aff3d467_18 = value_18
        value_20 = local_t2p_l3337_33c6651242_13
        value_21 = local_t2p_l3338_42aff3d467_18
        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_20, value_21, True)
        local_t2p_l3339_92be4676c5_22 = value_22
        value_24 = local_t2p_l3339_92be4676c5_22
        value_25 = local_t2p_l3337_33c6651242_13
        value_26 = local_t2p_l3338_42aff3d467_18
        value_27 = "const "
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
        value_29 = local_t2p_l3331_e95f03ea3f_5
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29, True)
        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_30, True)
        value_32 = " = "
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_31, value_33, True)
        value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_28, value_34, True)
        value_36 = local_t2p_l3327_91aa1147b3_1
        value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_36, True)
        value_38 = "["
        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
        value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_37, value_39, True)
        value_41 = local_t2p_l3330_5e325d9e76_4
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41, True)
        value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_42, True)
        value_44 = "];"
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
        value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_43, value_45, True)
        value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_40, value_46, True)
        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_35, value_47, True)
        value_49 = _Cell(value_48)
        value_50 = _Vector([value_49], 1)
        local_t2p_l3340_d54da8f489_50 = _Cell(value_50)
        value_52 = local_t2p_l3340_d54da8f489_50
        value_53 = value_52
        value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_24, value_25, value_26, value_53, True)
        value_55 = value_54
        value_56 = local_t2p_l3336_39d487ea1c_11
        def value_57():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_57()
            return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396), (state, ))
        value_58 = value_57()
        value_59 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:11456", "compileChild", 4.0, "function compileChild(doc, ctx, schema, accessor, needsValue = true) {\n    const contentLen = doc.content.length;\n    const constantCount = ctx.constants.size;\n    const constantCounter = ctx.constantCounter;\n    const varCounter = ctx.varCounter;\n    try {\n        return generateCheck(doc, ctx, schema, accessor, needsValue);\n    }\n    catch (err) {\n        if (!(err instanceof ZodCompileUnsupportedError) || !err.islandable)\n            throw err;\n        doc.content.length = contentLen;\n        if (ctx.constants.size > constantCount) {\n            const trailing = Array.from(ctx.constants.keys()).slice(constantCount);\n            for (const k of trailing)\n                ctx.constants.delete(k);\n        }\n        ctx.constantCounter = constantCounter;\n        ctx.varCounter = varCounter;\n        return emitRuntimeIsland(doc, ctx, schema, accessor);\n    }\n}", True, True, value_58, True)
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_61 = local_t2p_l3335_fc2ee58157_9
        value_62 = _Cell(value_61)
        value_63 = local_t2p_l3326_d331f9726f_0
        value_64 = _Cell(value_63)
        value_65 = local_t2p_l3328_9ad2bfd0f0_2
        value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65, True)
        value_67 = _Cell(value_66)
        value_68 = local_t2p_l3331_e95f03ea3f_5
        value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68, True)
        value_70 = _Cell(value_69)
        value_71 = _Vector([value_62, value_64, value_67, value_70], 4)
        local_t2p_l3341_d35751435c_71 = _Cell(value_71)
        value_73 = local_t2p_l3341_d35751435c_71
        value_74 = value_73
        value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_59, value_60, value_74, "compileChild", True, True)
        value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_56, value_75, True)
        value_77 = local_t2p_l3335_fc2ee58157_9
        local_t2p_l3342_12ec423b7e_77 = value_77
        value_79 = local_t2p_l3342_12ec423b7e_77
        value_80 = "write"
        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
        value_82 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_79, value_81, True)
        local_t2p_l3343_17f29730df_82 = value_82
        value_84 = local_t2p_l3342_12ec423b7e_77
        value_85 = local_t2p_l3343_17f29730df_82
        value_86 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_84, value_85, True)
        local_t2p_l3344_46a6be13f7_86 = value_86
        value_88 = local_t2p_l3344_46a6be13f7_86
        value_89 = local_t2p_l3342_12ec423b7e_77
        value_90 = local_t2p_l3343_17f29730df_82
        value_91 = ""
        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
        value_93 = local_t2p_l3329_6352c0c9cb_3
        value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_93, True)
        value_95 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_94, True)
        value_96 = "["
        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
        value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_95, value_97, True)
        value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_92, value_98, True)
        value_100 = local_t2p_l3330_5e325d9e76_4
        value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_100, True)
        value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_101, True)
        value_103 = "] = "
        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_103,))
        value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_102, value_104, True)
        value_106 = local_t2p_l3336_39d487ea1c_11
        value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106, True)
        value_108 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_107, True)
        value_109 = ";"
        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_109,))
        value_111 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_108, value_110, True)
        value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_105, value_111, True)
        value_113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_99, value_112, True)
        value_114 = _Cell(value_113)
        value_115 = _Vector([value_114], 1)
        local_t2p_l3345_f8a30502d6_115 = _Cell(value_115)
        value_117 = local_t2p_l3345_f8a30502d6_115
        value_118 = value_117
        value_119 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_88, value_89, value_90, value_118, True)
        value_120 = value_119
        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_121
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_551cb1a2f4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_551cb1a2f4(state, local_t2p_l3415_db84b79d22_0, local_t2p_l3416_442bdf858d_1, local_t2p_l3417_de4d0dd0af_2, local_t2p_l3418_bb84134dcd_3, local_t2p_l3419_d000d2b686_4, local_t2p_l3420_a864d23461_5, local_t2p_l3421_74c0d8045e_6, local_t2p_l3422_775086789b_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_551cb1a2f4"
    if not _by_value:
        local_t2p_l3415_db84b79d22_0 = local_t2p_l3415_db84b79d22_0._value if not local_t2p_l3415_db84b79d22_0._state else local_t2p_l3415_db84b79d22_0.get()
        local_t2p_l3416_442bdf858d_1 = local_t2p_l3416_442bdf858d_1._value if not local_t2p_l3416_442bdf858d_1._state else local_t2p_l3416_442bdf858d_1.get()
        local_t2p_l3417_de4d0dd0af_2 = local_t2p_l3417_de4d0dd0af_2._value if not local_t2p_l3417_de4d0dd0af_2._state else local_t2p_l3417_de4d0dd0af_2.get()
        local_t2p_l3418_bb84134dcd_3 = local_t2p_l3418_bb84134dcd_3._value if not local_t2p_l3418_bb84134dcd_3._state else local_t2p_l3418_bb84134dcd_3.get()
        local_t2p_l3422_775086789b_7 = local_t2p_l3422_775086789b_7._value if not local_t2p_l3422_775086789b_7._state else local_t2p_l3422_775086789b_7.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_551cb1a2f4, unit_51fda80c043a, unit_67ea2f6cc884, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_551cb1a2f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_551cb1a2f4 = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "branchOutput", False, True)
        local_t2p_l3423_845dd0b560_9 = value_9
        value_11 = local_t2p_l3423_845dd0b560_9
        def value_12():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_12()
            return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
        value_13 = value_12()
        value_14 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243", "generateCheck", 4.0, "function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}", True, True, value_13, True)
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_16 = local_t2p_l3422_775086789b_7
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l3415_db84b79d22_0
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l3418_bb84134dcd_3
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l3416_442bdf858d_1
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_17, value_19, value_21, value_23], 4)
        local_t2p_l3424_d24daca6a5_24 = _Cell(value_24)
        value_26 = local_t2p_l3424_d24daca6a5_24
        value_27 = value_26
        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_14, value_15, value_27, "generateCheck", True, True)
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_28, True)
        value_30 = local_t2p_l3422_775086789b_7
        local_t2p_l3425_330ce8f53c_30 = value_30
        value_32 = local_t2p_l3425_330ce8f53c_30
        value_33 = "write"
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
        value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_32, value_34, True)
        local_t2p_l3426_51c0f60b32_35 = value_35
        value_37 = local_t2p_l3425_330ce8f53c_30
        value_38 = local_t2p_l3426_51c0f60b32_35
        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_37, value_38, True)
        local_t2p_l3427_fa9da9f98b_39 = value_39
        value_41 = local_t2p_l3427_fa9da9f98b_39
        value_42 = local_t2p_l3425_330ce8f53c_30
        value_43 = local_t2p_l3426_51c0f60b32_35
        value_44 = ""
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
        value_46 = local_t2p_l3417_de4d0dd0af_2
        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
        value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_47, True)
        value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_45, value_48, True)
        value_50 = " = "
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
        value_52 = local_t2p_l3423_845dd0b560_9
        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52, True)
        value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_53, True)
        value_55 = ";"
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
        value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_54, value_56, True)
        value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_51, value_57, True)
        value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_49, value_58, True)
        value_60 = _Cell(value_59)
        value_61 = _Vector([value_60], 1)
        local_t2p_l3428_2a1a751935_61 = _Cell(value_61)
        value_63 = local_t2p_l3428_2a1a751935_61
        value_64 = value_63
        value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_41, value_42, value_43, value_64, True)
        value_66 = value_65
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_67
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_90e5fc1a16 = False
def fn____npm_cache_packages_e149b34141797f1bdf_90e5fc1a16(state, local_t2p_l3471_cc85743ba9_0, local_t2p_l3472_a9e5dc2c64_1, local_t2p_l3473_7292f3eb38_2, local_t2p_l3474_a584154a04_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_90e5fc1a16"
    if not _by_value:
        local_t2p_l3471_cc85743ba9_0 = local_t2p_l3471_cc85743ba9_0._value if not local_t2p_l3471_cc85743ba9_0._state else local_t2p_l3471_cc85743ba9_0.get()
        local_t2p_l3472_a9e5dc2c64_1 = local_t2p_l3472_a9e5dc2c64_1._value if not local_t2p_l3472_a9e5dc2c64_1._state else local_t2p_l3472_a9e5dc2c64_1.get()
        local_t2p_l3474_a584154a04_3 = local_t2p_l3474_a584154a04_3._value if not local_t2p_l3474_a584154a04_3._state else local_t2p_l3474_a584154a04_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_90e5fc1a16, unit_116b1926e7a0, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_90e5fc1a16:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_6 as unit_116b1926e7a0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_90e5fc1a16 = True
    try:
        value_5 = local_t2p_l3472_a9e5dc2c64_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l3474_a584154a04_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3471_cc85743ba9_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l3474_a584154a04_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l3474_a584154a04_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l3474_a584154a04_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l3474_a584154a04_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = local_t2p_l3474_a584154a04_3
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 4.0, True)
        value_21 = local_t2p_l3474_a584154a04_3
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 5.0, True)
        value_23 = unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_f6d86644c9(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, value_20, value_22, True)
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_27ca41793a = False
def fn____npm_cache_packages_e149b34141797f1bdf_27ca41793a(state, local_t2p_l3675_fade0ef370_0, local_t2p_l3676_b0de08b962_1, local_t2p_l3677_cc2af31005_2, local_t2p_l3678_ef54f503e0_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_27ca41793a"
    if not _by_value:
        local_t2p_l3678_ef54f503e0_3 = local_t2p_l3678_ef54f503e0_3._value if not local_t2p_l3678_ef54f503e0_3._state else local_t2p_l3678_ef54f503e0_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_27ca41793a, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_27ca41793a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_27ca41793a = True
    try:
        value_5 = local_t2p_l3678_ef54f503e0_3
        local_t2p_l3679_fe9c90829c_5 = value_5
        value_7 = local_t2p_l3679_fe9c90829c_5
        value_8 = "write"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l3680_bf2fc2cf3b_10 = value_10
        value_12 = local_t2p_l3679_fe9c90829c_5
        value_13 = local_t2p_l3680_bf2fc2cf3b_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l3681_bc52da312e_14 = value_14
        value_16 = local_t2p_l3681_bc52da312e_14
        value_17 = local_t2p_l3679_fe9c90829c_5
        value_18 = local_t2p_l3680_bf2fc2cf3b_10
        value_19 = "const result = inner._zod.run({ value: input, issues: [] }, {});"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l3682_8d0b11c933_22 = _Cell(value_22)
        value_24 = local_t2p_l3682_8d0b11c933_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_25, True)
        value_27 = value_26
        value_28 = local_t2p_l3678_ef54f503e0_3
        local_t2p_l3683_b82c385235_28 = value_28
        value_30 = local_t2p_l3683_b82c385235_28
        value_31 = "write"
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_30, value_32, True)
        local_t2p_l3684_4cc038cb64_33 = value_33
        value_35 = local_t2p_l3683_b82c385235_28
        value_36 = local_t2p_l3684_4cc038cb64_33
        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_35, value_36, True)
        local_t2p_l3685_ddfc131af5_37 = value_37
        value_39 = local_t2p_l3685_ddfc131af5_37
        value_40 = local_t2p_l3683_b82c385235_28
        value_41 = local_t2p_l3684_4cc038cb64_33
        value_42 = "return result.issues.length === 0 ? result.value : INVALID;"
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
        value_44 = _Cell(value_43)
        value_45 = _Vector([value_44], 1)
        local_t2p_l3686_d5620d9a93_45 = _Cell(value_45)
        value_47 = local_t2p_l3686_d5620d9a93_45
        value_48 = value_47
        value_49 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_39, value_40, value_41, value_48, True)
        value_50 = value_49
        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_51
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e32621ca42 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e32621ca42(state, local_t2p_l3754_1cc061d93d_0, local_t2p_l3755_eeeb5850e9_1, local_t2p_l3756_84c7eec08c_2, local_t2p_l3757_2a1483c944_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e32621ca42"
    if not _by_value:
        local_t2p_l3754_1cc061d93d_0 = local_t2p_l3754_1cc061d93d_0._value if not local_t2p_l3754_1cc061d93d_0._state else local_t2p_l3754_1cc061d93d_0.get()
        local_t2p_l3755_eeeb5850e9_1 = local_t2p_l3755_eeeb5850e9_1._value if not local_t2p_l3755_eeeb5850e9_1._state else local_t2p_l3755_eeeb5850e9_1.get()
        local_t2p_l3757_2a1483c944_3 = local_t2p_l3757_2a1483c944_3._value if not local_t2p_l3757_2a1483c944_3._state else local_t2p_l3757_2a1483c944_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e32621ca42, unit_51fda80c043a, unit_71e806ae5b9b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e32621ca42:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_4 as unit_71e806ae5b9b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e32621ca42 = True
    try:
        value_5 = local_t2p_l3755_eeeb5850e9_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l3757_2a1483c944_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3754_1cc061d93d_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l3757_2a1483c944_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l3757_2a1483c944_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l3757_2a1483c944_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_07366b4d54(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_80097fdc8f = False
def fn____npm_cache_packages_e149b34141797f1bdf_80097fdc8f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_80097fdc8f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_80097fdc8f, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_80097fdc8f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_80097fdc8f = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "PATTERN_IS_COMPLETE", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
