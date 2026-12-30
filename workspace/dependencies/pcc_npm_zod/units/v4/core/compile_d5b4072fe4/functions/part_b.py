# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_8df311c3e3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8df311c3e3(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, local_t2p_l11_3de17e38ad_2, local_t2p_l12_ce5cecb714_3, local_t2p_l13_7c5e0b83ce_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8df311c3e3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8df311c3e3, unit_20d5a04e0279, unit_232313f05355, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_b0a1f694f5e0, unit_d79bc5f7d0bd, unit_fa6768f26563, unit_ffbe78d6f837
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8df311c3e3:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_e as unit_20d5a04e0279
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_a as unit_ffbe78d6f837
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8df311c3e3 = True
    with state._heap.frame(state, (local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, local_t2p_l11_3de17e38ad_2, local_t2p_l12_ce5cecb714_3, local_t2p_l13_7c5e0b83ce_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_6 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_8 = _Cell("parser")
                                _stmt_stack[-1].append(value_8)
                                value_9 = _Cell(False)
                                _stmt_stack[-1].append(value_9)
                                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                                _stmt_stack[-1].append(value_10)
                                local_t2p_l14_1e0578a88a_10 = _roots.bind(_Cell(value_10))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_12 = _Cell("clone")
                                _stmt_stack[-1].append(value_12)
                                value_13 = _Cell(False)
                                _stmt_stack[-1].append(value_13)
                                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                                _stmt_stack[-1].append(value_14)
                                local_t2p_l15_c11a0aeb31_14 = value_14
                                _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_14)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l14_1e0578a88a_10.get()
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:8138")
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell("compileFn")
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(2.0)
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell("function compileFn(schema, options) {\n    // Cycle-breaking is keyed on the parse context, which generated code never receives. `shape` can be a getter that throws (z.pick() with an unrecognized mask key), so treat \"can't tell\" as recursive.\n    let recursive = true;\n    try {\n        recursive = isRecursiveSchema(schema);\n    }\n    catch { }\n    if (recursive) {\n        throw new ZodCompileUnsupportedError(\"a schema whose subtree contains a reference cycle\");\n    }\n    const ctx = {\n        constants: new Map(),\n        constantCounter: 0,\n        varCounter: 0,\n        definite: true,\n    };\n    const doc = new Doc([\"input\"]);\n    const outputAccessor = generateCheck(doc, ctx, schema, \"input\", !options?.assertOnly);\n    // In assert mode a root that built nothing has already returned INVALID on every failure, so reaching the end means valid.\n    doc.write(outputAccessor === null ? `return true;` : `return ${outputAccessor};`);\n    // Build the function with hoisted constants Always include INVALID as the first constant\n    const constantNames = [\"INVALID\", ...ctx.constants.keys()];\n    const constantValues = [INVALID, ...ctx.constants.values()];\n    const code = doc.content.join(\"\\n\");\n    const fullCode = options?.debug\n        ? constantNames.length > 0\n            ? `// Constants: ${constantNames.join(\", \")}\\n${code}`\n            : code\n        : \"\";\n    const F = Function;\n    const factoryCode = `return (input) => {\\n${code}\\n}`;\n    let fn;\n    try {\n        const factory = new F(...constantNames, factoryCode);\n        fn = factory(...constantValues);\n    }\n    catch (err) {\n        // Malformed generated code (or a CSP environment rejecting `new Function`) surfaces as a typed error so the global shim falls back to the runtime instead of crashing with a raw SyntaxError/EvalError.\n        throw new ZodCompileUnsupportedError(`this schema (generated code failed to evaluate: ${err.message})`);\n    }\n    if (options?.debug) {\n        fn.code = fullCode;\n    }\n    fn.definite = ctx.definite;\n    return fn;\n}")
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(True)
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell(True)
                                _stmt_stack[-1].append(value_23)
                                def value_24():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_5e4dd1c6f3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_24()
                                    return _Function(unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_5e4dd1c6f3, invoke, clone, state._function_code(unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_5e4dd1c6f3), (state, ))
                                value_25 = _roots.keep(value_24())
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_18, value_19, value_20, value_21, value_22, value_23, value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                with _roots.heap.scope_context:
                                    try:
                                        value_31 = local_t2p_l12_ce5cecb714_3.get()
                                        value_32 = _Cell(value_31)
                                        value_33 = _Vector([value_32], 1)
                                        local_t2p_l16_0ee134e0ea_33 = _roots.bind(_Cell(value_33))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_35 = _roots.keep(local_t2p_l16_0ee134e0ea_33)
                                    value_36 = value_35
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell("compileFn")
                                _stmt_stack[-1].append(value_38)
                                value_39 = _Cell(True)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_28, value_30, value_37, value_38, value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_41)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_43 = local_t2p_l15_c11a0aeb31_14
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:3950")
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell("withParser")
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(2.0)
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell("function withParser(schema, parser) {\n    // generated code never receives the parse context, so only the runtime can close a reference cycle; compileFn refuses these too\n    if (isRecursiveSchema(schema)) {\n        throw new ZodCompileUnsupportedError(\"a schema whose subtree contains a reference cycle\");\n    }\n    const clone = util.clone(schema);\n    // Capture the source-of-truth runtime eagerly. If schema._zod.run is itself a shim installed by global-mode (`__originalRun` set), unwrap past it. Otherwise capturing the live property lazily would let a later self- replacement of schema._zod.run feed our wrapper back into itself.\n    const liveRun = schema._zod.run;\n    const originalRun = liveRun.__originalRun ?? liveRun;\n    // Delegate to the *original* schema's run on bypass/fallback, not the clone's. The original closed over its own `inst` at construction time, and issue payloads use that reference to derive things like the class name for `z.instanceof(Test)`; calling the clone's freshly-initialized run would push issues with `inst === clone` and diverge from the original schema's error messages.\n    const wrapped = (payload, ctx) => {\n        if (ctx?.async ||\n            ctx?.direction === \"backward\" ||\n            ctx?.skipChecks ||\n            ctx?.[FALLBACK_FLAG]) {\n            return originalRun(payload, ctx);\n        }\n        // A memoized back-edge: only the runtime can close a reference cycle, and a transform on one must raise $ZodCyclicError from its own parse.\n        if (ctx && isBackEdge(ctx, payload.value)) {\n            return originalRun(payload, ctx);\n        }\n        const out = parser(payload.value);\n        if (out !== INVALID) {\n            payload.value = out;\n            return payload;\n        }\n        // Mark this parse as runtime-driven: under global mode every nested schema carries its own compiled wrapper, and without the flag the parent's runtime fallback re-enters each child's fast path, running user callbacks a third time on invalid input.\n        if (ctx)\n            ctx[FALLBACK_FLAG] = true;\n        return originalRun(payload, ctx);\n    };\n    // Let later compiles of (or through) this run unwrap to the true runtime — both the global shim and repeated z.compile calls rely on this. The bag also carries the parser and the validator, so the standalone validate can skip the payload and wrapper on the happy path.\n    wrapped.__originalRun = originalRun;\n    clone._zod.bag.fallbackRun = originalRun;\n    // a supplied parser answers `validate` too: one implementation means parse and validate cannot disagree, and its undefined `definite` keeps the runtime re-parse on every rejection\n    clone._zod.bag.validator = parser;\n    clone._zod.run = wrapped;\n    // The fast parse/safeParse closures fall back through the source schema's methods. If the source is shim- or wrapper-managed, those methods route into a compiled run and would execute user callbacks a third time on invalid input — the plain method → wrapper path is exactly 2x, so skip.\n    if (!liveRun.__originalRun)\n        installCompiledUserMethods(clone, schema, parser);\n    return clone;\n}")
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell(True)
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(True)
                                _stmt_stack[-1].append(value_50)
                                def value_51():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_4586195d40(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_51()
                                    return _Function(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_4586195d40, invoke, clone, state._function_code(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_4586195d40), (state, ))
                                value_52 = _roots.keep(value_51())
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_45, value_46, value_47, value_48, value_49, value_50, value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_58 = local_t2p_l12_ce5cecb714_3.get()
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = local_t2p_l14_1e0578a88a_10.get()
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = _Cell(value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_61)
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = _Cell(value_62)
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = _roots.keep(_Vector([value_59, value_63], 2))
                                        local_t2p_l17_abcbcd630c_64 = _roots.bind(_Cell(value_64))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_66 = _roots.keep(local_t2p_l17_abcbcd630c_64)
                                    value_67 = value_66
                                value_68 = _Cell(value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = _Cell("withParser")
                                _stmt_stack[-1].append(value_69)
                                value_70 = _Cell(True)
                                _stmt_stack[-1].append(value_70)
                                value_71 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_55, value_57, value_68, value_69, value_70)
                                _stmt_stack[-1].append(value_71)
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_44, value_72)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_74 = local_t2p_l15_c11a0aeb31_14
                                        value_75 = _Cell(value_74)
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = _Cell(value_76)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = _Cell("_zod")
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_77, value_78)
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = _Cell(value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = _Cell("bag")
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_80, value_81)
                                        _stmt_stack[-1].append(value_82)
                                        local_t2p_l18_8601e4b9fd_82 = value_82
                                        _roots.scopes[-1].append(local_t2p_l18_8601e4b9fd_82)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_84 = "validator"
                                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                                        local_t2p_l19_4c1a73dcb3_85 = value_85
                                        _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_85)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_87 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:1960")
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = _Cell("compileValidator")
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = _Cell(2.0)
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = _Cell("function compileValidator(schema, parser) {\n    try {\n        return compileFn(schema, { assertOnly: true });\n    }\n    catch {\n        return parser;\n    }\n}")
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = _Cell(True)
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = _Cell(True)
                                            _stmt_stack[-1].append(value_92)
                                            def value_93():
                                                def invoke(argument0, argument1, argument2, argument3):
                                                    return unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_332c7dd069(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    return value_93()
                                                return _Function(unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_332c7dd069, invoke, clone, state._function_code(unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_332c7dd069), (state, ))
                                            value_94 = _roots.keep(value_93())
                                            value_95 = _Cell(value_94)
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_87, value_88, value_89, value_90, value_91, value_92, value_95)
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = _Cell(value_96)
                                            _stmt_stack[-1].append(value_97)
                                            value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_98)
                                            value_99 = _Cell(value_98)
                                            _stmt_stack[-1].append(value_99)
                                            def value_100():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_101 = local_t2p_l12_ce5cecb714_3.get()
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = _Cell(value_101)
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = local_t2p_l14_1e0578a88a_10.get()
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = _Cell(value_103)
                                                        _stmt_stack[-1].append(value_104)
                                                        value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_104)
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = _Cell(value_105)
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = _roots.keep(_Vector([value_102, value_106], 2))
                                                        local_t2p_l20_414de710bd_107 = _roots.bind(_Cell(value_107))
                                                    value_109 = _roots.keep(local_t2p_l20_414de710bd_107)
                                                    value_110 = value_109
                                                return value_110
                                            value_111 = _roots.keep(value_100())
                                            value_112 = _Cell(value_111)
                                            _stmt_stack[-1].append(value_112)
                                            value_113 = _Cell("compileValidator")
                                            _stmt_stack[-1].append(value_113)
                                            value_114 = _Cell(True)
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_97, value_99, value_112, value_113, value_114)
                                            _stmt_stack[-1].append(value_115)
                                            local_t2p_l21_5df930dc86_115 = value_115
                                            _roots.scopes[-1].append(local_t2p_l21_5df930dc86_115)
                                        _stmt_stack.append([])
                                        try:
                                            value_117 = local_t2p_l18_8601e4b9fd_82
                                            value_118 = _Cell(value_117)
                                            _stmt_stack[-1].append(value_118)
                                            value_119 = local_t2p_l19_4c1a73dcb3_85
                                            value_120 = _Cell(value_119)
                                            _stmt_stack[-1].append(value_120)
                                            value_121 = local_t2p_l21_5df930dc86_115
                                            value_122 = _Cell(value_121)
                                            _stmt_stack[-1].append(value_122)
                                            value_123 = _Cell(True)
                                            _stmt_stack[-1].append(value_123)
                                            value_124 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_118, value_120, value_122, value_123)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_125 = local_t2p_l21_5df930dc86_115
                                        value_126 = value_125
                                    value_127 = _roots.keep(value_126)
                            _stmt_stack.append([])
                            try:
                                value_128 = local_t2p_l15_c11a0aeb31_14
                                value_129 = _Cell(value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_129)
                                _stmt_stack[-1].append(value_130)
                                raise _Return(value_130)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                    except _Thrown as value_7:
                        if value_7.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l22_ac72df1520_130 = _roots.bind(_Cell(value_7.value))
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_132 = local_t2p_l13_7c5e0b83ce_4.get()
                                            local_t2p_l23_70c7383ef8_132 = value_132
                                            _roots.scopes[-1].append(local_t2p_l23_70c7383ef8_132)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_134 = local_t2p_l23_70c7383ef8_132
                                        value_135 = value_134.tag
                                        value_136 = value_135 == 0
                                        value_137 = value_136
                                        if not value_136:
                                            value_138 = local_t2p_l23_70c7383ef8_132
                                            value_139 = value_138.tag
                                            value_140 = value_139 == 1
                                            value_137 = value_140
                                        if value_137:
                                            value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_142)
                                            value_141 = value_142
                                        else:
                                            value_143 = local_t2p_l23_70c7383ef8_132
                                            value_144 = _Cell(value_143)
                                            _stmt_stack[-1].append(value_144)
                                            value_145 = _Cell("strict")
                                            _stmt_stack[-1].append(value_145)
                                            value_146 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_144, value_145)
                                            _stmt_stack[-1].append(value_146)
                                            value_141 = value_146
                                        value_147 = _roots.keep(value_141)
                                    value_148 = _Cell(value_147)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_148)
                                    if value_149:
                                        def value_150():
                                            _stmt_stack.append([])
                                            try:
                                                value_151 = local_t2p_l22_ac72df1520_130.get()
                                                _stmt_stack[-1].append(value_151)
                                                raise _Thrown("_exception_e18b50ad06c684", value_151, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_150()
                                    else:
                                        pass
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_152 = local_t2p_l12_ce5cecb714_3.get()
                                    _stmt_stack[-1].append(value_152)
                                    raise _Return(value_152)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
            _stmt_stack.append([])
            try:
                value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_153)
                raise _Return(value_153)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ec59414b10 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ec59414b10(state, local_t2p_l908_7db36b2428_0, local_t2p_l909_909fbe256a_1, local_t2p_l910_a5cac83124_2, local_t2p_l911_219720eed0_3, local_t2p_l912_0f23a44815_4, local_t2p_l913_fad8ad5d81_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ec59414b10"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec59414b10, unit_232313f05355, unit_3d0c4d3b503e, unit_67ea2f6cc884, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec59414b10:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec59414b10 = True
    with state._heap.frame(state, (local_t2p_l908_7db36b2428_0, local_t2p_l909_909fbe256a_1, local_t2p_l910_a5cac83124_2, local_t2p_l911_219720eed0_3, local_t2p_l912_0f23a44815_4, local_t2p_l913_fad8ad5d81_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("def")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l914_cc39e8f058_9 = value_9
                _roots.scopes[-1].append(local_t2p_l914_cc39e8f058_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_11 = local_t2p_l911_219720eed0_3.get()
                        local_t2p_l915_8f4ac80bf9_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l915_8f4ac80bf9_11)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l915_8f4ac80bf9_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "write"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l916_39a91f0ae6_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l916_39a91f0ae6_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l915_8f4ac80bf9_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l916_39a91f0ae6_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l917_2f1829726b_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l917_2f1829726b_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l917_2f1829726b_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l915_8f4ac80bf9_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l916_39a91f0ae6_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_32 = "if (typeof "
                            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l913_fad8ad5d81_5.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_34, value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = " !== \"number\" || !Number.isFinite("
                            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = local_t2p_l913_fad8ad5d81_5.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = ")) return INVALID;"
                            value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_47, value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_43, value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_40, value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _roots.keep(_Vector([value_56], 1))
                            local_t2p_l918_0317907e44_57 = _roots.bind(_Cell(value_57))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_59 = _roots.keep(local_t2p_l918_0317907e44_57)
                        value_60 = value_59
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = value_62
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_64 = local_t2p_l914_cc39e8f058_9
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l912_0f23a44815_4.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell("_zod")
                _stmt_stack[-1].append(value_68)
                value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_67, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell("def")
                _stmt_stack[-1].append(value_71)
                value_72 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_70, value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_65, value_73)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_75 = local_t2p_l914_cc39e8f058_9
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell("check")
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_78, value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = "number_format"
                        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_81, value_84)
                        value_86 = value_85
                        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_86,))
                        _stmt_stack[-1].append(value_87)
                        local_t2p_l919_656cf0cafa_87 = value_87
                        _roots.scopes[-1].append(local_t2p_l919_656cf0cafa_87)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_89 = local_t2p_l919_656cf0cafa_87
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_90)
                    if value_91:
                        value_93 = local_t2p_l914_cc39e8f058_9
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell("format")
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_96, value_97)
                        _stmt_stack[-1].append(value_98)
                        value_92 = value_98
                    else:
                        value_99 = local_t2p_l919_656cf0cafa_87
                        value_92 = value_99
                    value_100 = _roots.keep(value_92)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_101)
                if value_102:
                    _stmt_stack.append([])
                    try:
                        value_103 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:20514")
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell("generateNumberFormatCheck")
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(3.0)
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell("function generateNumberFormatCheck(doc, def, accessor) {\n    const format = def.format;\n    switch (format) {\n        case \"safeint\":\n            doc.write(`if (!Number.isSafeInteger(${accessor})) return INVALID;`);\n            break;\n        case \"int32\":\n            doc.write(`if (!Number.isInteger(${accessor}) || ${accessor} < -2147483648 || ${accessor} > 2147483647) return INVALID;`);\n            break;\n        case \"uint32\":\n            doc.write(`if (!Number.isInteger(${accessor}) || ${accessor} < 0 || ${accessor} > 4294967295) return INVALID;`);\n            break;\n        case \"float32\":\n            // Float32 range per util.NUMBER_FORMAT_RANGES\n            doc.write(`if (!Number.isFinite(${accessor}) || ${accessor} < -3.4028234663852886e38 || ${accessor} > 3.4028234663852886e38) return INVALID;`);\n            break;\n        case \"float64\":\n            doc.write(`if (!Number.isFinite(${accessor})) return INVALID;`);\n            break;\n        default: {\n            void format;\n            throw new ZodCompileUnsupportedError(`number format ${format}`);\n        }\n    }\n}")
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(True)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(True)
                        _stmt_stack[-1].append(value_108)
                        def value_109():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_6cea7a072a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_109()
                            return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_6cea7a072a, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_6cea7a072a), (state, ))
                        value_110 = _roots.keep(value_109())
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_103, value_104, value_105, value_106, value_107, value_108, value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_116 = local_t2p_l911_219720eed0_3.get()
                                _stmt_stack[-1].append(value_116)
                                value_117 = _Cell(value_116)
                                _stmt_stack[-1].append(value_117)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_118 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_118)
                                        local_t2p_l920_69fd72e8f7_118 = value_118
                                        _roots.scopes[-1].append(local_t2p_l920_69fd72e8f7_118)
                                    with _roots.heap.statement_context:
                                        value_120 = local_t2p_l920_69fd72e8f7_118
                                        value_121 = _Cell(value_120)
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = _Cell("format")
                                        _stmt_stack[-1].append(value_122)
                                        value_123 = local_t2p_l914_cc39e8f058_9
                                        value_124 = _Cell(value_123)
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_124)
                                        _stmt_stack[-1].append(value_125)
                                        value_126 = _Cell(value_125)
                                        _stmt_stack[-1].append(value_126)
                                        value_127 = _Cell("format")
                                        _stmt_stack[-1].append(value_127)
                                        value_128 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_126, value_127)
                                        _stmt_stack[-1].append(value_128)
                                        value_129 = _Cell(value_128)
                                        _stmt_stack[-1].append(value_129)
                                        value_130 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_121, value_122, value_129)
                                    value_131 = local_t2p_l920_69fd72e8f7_118
                                    value_132 = value_131
                                value_133 = _Cell(value_132)
                                _stmt_stack[-1].append(value_133)
                                value_134 = local_t2p_l913_fad8ad5d81_5.get()
                                _stmt_stack[-1].append(value_134)
                                value_135 = _Cell(value_134)
                                _stmt_stack[-1].append(value_135)
                                value_136 = _roots.keep(_Vector([value_117, value_133, value_135], 3))
                                local_t2p_l921_7b8cf40a5a_136 = _roots.bind(_Cell(value_136))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_138 = _roots.keep(local_t2p_l921_7b8cf40a5a_136)
                            value_139 = value_138
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell("generateNumberFormatCheck")
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell(True)
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_113, value_115, value_140, value_141, value_142)
                        _stmt_stack[-1].append(value_143)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_144 = local_t2p_l913_fad8ad5d81_5.get()
                _roots.operands[0].append(value_144)
                return value_144
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_145)
                return value_145
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ae67f61e6f = False
def fn____npm_cache_packages_e149b34141797f1bdf_ae67f61e6f(state, local_t2p_l2058_19d22b17ee_0, local_t2p_l2059_8a28fed5bd_1, local_t2p_l2060_27627d0809_2, local_t2p_l2061_8bd6a5e5f5_3, local_t2p_l2062_97c7cb64ef_4, local_t2p_l2063_eb7db15486_5, local_t2p_l2064_4787004fb5_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ae67f61e6f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ae67f61e6f, unit_232313f05355, unit_4d89f1d7a209, unit_8bbb157562b1, unit_8fa2f7a08b7e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b33c606c9e38, unit_d68edc6a040f, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ae67f61e6f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_9 as unit_8fa2f7a08b7e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_c as unit_d68edc6a040f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ae67f61e6f = True
    with state._heap.frame(state, (local_t2p_l2058_19d22b17ee_0, local_t2p_l2059_8a28fed5bd_1, local_t2p_l2060_27627d0809_2, local_t2p_l2061_8bd6a5e5f5_3, local_t2p_l2062_97c7cb64ef_4, local_t2p_l2063_eb7db15486_5, local_t2p_l2064_4787004fb5_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("def")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2065_f818bd569b_10 = value_10
                _roots.scopes[-1].append(local_t2p_l2065_f818bd569b_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("outputVar")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l2066_d5a66c5a64_14 = value_14
                _roots.scopes[-1].append(local_t2p_l2066_d5a66c5a64_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("kVar")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l2067_d8eca857ac_18 = value_18
                _roots.scopes[-1].append(local_t2p_l2067_d8eca857ac_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("valVar")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l2068_5377bab668_22 = value_22
                _roots.scopes[-1].append(local_t2p_l2068_5377bab668_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l2065_f818bd569b_10
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2063_eb7db15486_5.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("_zod")
                _stmt_stack[-1].append(value_28)
                value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("def")
                _stmt_stack[-1].append(value_31)
                value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_25, value_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_35 = local_t2p_l2061_8bd6a5e5f5_3.get()
                        local_t2p_l2069_8a3b829e20_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l2069_8a3b829e20_35)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l2069_8a3b829e20_35
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = "write"
                        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_38, value_41)
                        _stmt_stack[-1].append(value_42)
                        local_t2p_l2070_dfad6d69bb_42 = value_42
                        _roots.scopes[-1].append(local_t2p_l2070_dfad6d69bb_42)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l2069_8a3b829e20_35
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l2070_dfad6d69bb_42
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_45, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l2071_b6da5a1728_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l2071_b6da5a1728_48)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_50 = local_t2p_l2071_b6da5a1728_48
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = local_t2p_l2069_8a3b829e20_35
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = local_t2p_l2070_dfad6d69bb_42
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_56 = "if (!("
                            value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = local_t2p_l2064_4787004fb5_6.get()
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = " instanceof Map)) return INVALID;"
                            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_62, value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_58, value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _roots.keep(_Vector([value_69], 1))
                            local_t2p_l2072_1a51a01082_70 = _roots.bind(_Cell(value_70))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_72 = _roots.keep(local_t2p_l2072_1a51a01082_70)
                        value_73 = value_72
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_51, value_53, value_55, value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = value_75
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_77 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:57091")
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell("generateSizeGate")
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(3.0)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell("function generateSizeGate(doc, schema, size) {\n    for (const [max, check] of util.sizeCaps(schema._zod.def.checks)) {\n        doc.write(`if (${size} > ${numericOperand(max, check._zod.def.check)}) return INVALID;`);\n    }\n}")
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(True)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(True)
                _stmt_stack[-1].append(value_82)
                def value_83():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_142463df74(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_83()
                    return _Function(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_142463df74, invoke, clone, state._function_code(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_142463df74), (state, ))
                value_84 = _roots.keep(value_83())
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_77, value_78, value_79, value_80, value_81, value_82, value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_90 = local_t2p_l2061_8bd6a5e5f5_3.get()
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = local_t2p_l2063_eb7db15486_5.get()
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = ""
                        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = local_t2p_l2064_4787004fb5_6.get()
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = ".size"
                        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_100, value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_96, value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _roots.keep(_Vector([value_91, value_93, value_107], 3))
                        local_t2p_l2073_d9ae32f1cd_108 = _roots.bind(_Cell(value_108))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_110 = _roots.keep(local_t2p_l2073_d9ae32f1cd_108)
                    value_111 = value_110
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell("generateSizeGate")
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(True)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_87, value_89, value_112, value_113, value_114)
                _stmt_stack[-1].append(value_115)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_116 = local_t2p_l2066_d5a66c5a64_14
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell("newVar")
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(1.0)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(True)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(True)
                _stmt_stack[-1].append(value_123)
                def value_124():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_124()
                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                value_125 = _roots.keep(value_124())
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_118, value_119, value_120, value_121, value_122, value_123, value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                with _roots.heap.scope_context:
                    try:
                        value_131 = local_t2p_l2062_97c7cb64ef_4.get()
                        value_132 = _Cell(value_131)
                        value_133 = _Vector([value_132], 1)
                        local_t2p_l2074_aa09c032c7_133 = _roots.bind(_Cell(value_133))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_135 = _roots.keep(local_t2p_l2074_aa09c032c7_133)
                    value_136 = value_135
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell("newVar")
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(True)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_128, value_130, value_137, value_138, value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_117, value_141)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_143 = local_t2p_l2067_d8eca857ac_18
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell("newVar")
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(1.0)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(True)
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(True)
                _stmt_stack[-1].append(value_150)
                def value_151():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_151()
                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                value_152 = _roots.keep(value_151())
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_145, value_146, value_147, value_148, value_149, value_150, value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                with _roots.heap.scope_context:
                    try:
                        value_158 = local_t2p_l2062_97c7cb64ef_4.get()
                        value_159 = _Cell(value_158)
                        value_160 = _Vector([value_159], 1)
                        local_t2p_l2075_a1551d4a7a_160 = _roots.bind(_Cell(value_160))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_162 = _roots.keep(local_t2p_l2075_a1551d4a7a_160)
                    value_163 = value_162
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell("newVar")
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell(True)
                _stmt_stack[-1].append(value_166)
                value_167 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_155, value_157, value_164, value_165, value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_144, value_168)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_170 = local_t2p_l2068_5377bab668_22
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell("newVar")
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell(1.0)
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(True)
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell(True)
                _stmt_stack[-1].append(value_177)
                def value_178():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_178()
                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                value_179 = _roots.keep(value_178())
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_172, value_173, value_174, value_175, value_176, value_177, value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                with _roots.heap.scope_context:
                    try:
                        value_185 = local_t2p_l2062_97c7cb64ef_4.get()
                        value_186 = _Cell(value_185)
                        value_187 = _Vector([value_186], 1)
                        local_t2p_l2076_9111a9729a_187 = _roots.bind(_Cell(value_187))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_189 = _roots.keep(local_t2p_l2076_9111a9729a_187)
                    value_190 = value_189
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell("newVar")
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(True)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_182, value_184, value_191, value_192, value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_171, value_195)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_197 = local_t2p_l2061_8bd6a5e5f5_3.get()
                        local_t2p_l2077_098d73c45b_197 = value_197
                        _roots.scopes[-1].append(local_t2p_l2077_098d73c45b_197)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_199 = local_t2p_l2077_098d73c45b_197
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = "write"
                        value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_201,))
                        _stmt_stack[-1].append(value_202)
                        value_203 = _Cell(value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_200, value_203)
                        _stmt_stack[-1].append(value_204)
                        local_t2p_l2078_8b5896a18e_204 = value_204
                        _roots.scopes[-1].append(local_t2p_l2078_8b5896a18e_204)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_206 = local_t2p_l2077_098d73c45b_197
                        value_207 = _Cell(value_206)
                        _stmt_stack[-1].append(value_207)
                        value_208 = local_t2p_l2078_8b5896a18e_204
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_207, value_209)
                        _stmt_stack[-1].append(value_210)
                        local_t2p_l2079_8512047026_210 = value_210
                        _roots.scopes[-1].append(local_t2p_l2079_8512047026_210)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_212 = local_t2p_l2079_8512047026_210
                    value_213 = _Cell(value_212)
                    _stmt_stack[-1].append(value_213)
                    value_214 = local_t2p_l2077_098d73c45b_197
                    value_215 = _Cell(value_214)
                    _stmt_stack[-1].append(value_215)
                    value_216 = local_t2p_l2078_8b5896a18e_204
                    value_217 = _Cell(value_216)
                    _stmt_stack[-1].append(value_217)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_218 = "const "
                            value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_218,))
                            _stmt_stack[-1].append(value_219)
                            value_220 = _Cell(value_219)
                            _stmt_stack[-1].append(value_220)
                            value_221 = local_t2p_l2066_d5a66c5a64_14
                            value_222 = _Cell(value_221)
                            _stmt_stack[-1].append(value_222)
                            value_223 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_222)
                            _stmt_stack[-1].append(value_223)
                            value_224 = _Cell(value_223)
                            _stmt_stack[-1].append(value_224)
                            value_225 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_224)
                            _stmt_stack[-1].append(value_225)
                            value_226 = _Cell(value_225)
                            _stmt_stack[-1].append(value_226)
                            value_227 = " = new Map();"
                            value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_227,))
                            _stmt_stack[-1].append(value_228)
                            value_229 = _Cell(value_228)
                            _stmt_stack[-1].append(value_229)
                            value_230 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_226, value_229)
                            _stmt_stack[-1].append(value_230)
                            value_231 = _Cell(value_230)
                            _stmt_stack[-1].append(value_231)
                            value_232 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_220, value_231)
                            _stmt_stack[-1].append(value_232)
                            value_233 = _Cell(value_232)
                            _stmt_stack[-1].append(value_233)
                            value_234 = _roots.keep(_Vector([value_233], 1))
                            local_t2p_l2080_34b6c3a29c_234 = _roots.bind(_Cell(value_234))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_236 = _roots.keep(local_t2p_l2080_34b6c3a29c_234)
                        value_237 = value_236
                    value_238 = _Cell(value_237)
                    _stmt_stack[-1].append(value_238)
                    value_239 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_213, value_215, value_217, value_238)
                    _stmt_stack[-1].append(value_239)
                    value_240 = value_239
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_241 = local_t2p_l2061_8bd6a5e5f5_3.get()
                        local_t2p_l2081_91e746e817_241 = value_241
                        _roots.scopes[-1].append(local_t2p_l2081_91e746e817_241)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_243 = local_t2p_l2081_91e746e817_241
                        value_244 = _Cell(value_243)
                        _stmt_stack[-1].append(value_244)
                        value_245 = "write"
                        value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_245,))
                        _stmt_stack[-1].append(value_246)
                        value_247 = _Cell(value_246)
                        _stmt_stack[-1].append(value_247)
                        value_248 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_244, value_247)
                        _stmt_stack[-1].append(value_248)
                        local_t2p_l2082_b133ec412f_248 = value_248
                        _roots.scopes[-1].append(local_t2p_l2082_b133ec412f_248)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_250 = local_t2p_l2081_91e746e817_241
                        value_251 = _Cell(value_250)
                        _stmt_stack[-1].append(value_251)
                        value_252 = local_t2p_l2082_b133ec412f_248
                        value_253 = _Cell(value_252)
                        _stmt_stack[-1].append(value_253)
                        value_254 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_251, value_253)
                        _stmt_stack[-1].append(value_254)
                        local_t2p_l2083_eb28528119_254 = value_254
                        _roots.scopes[-1].append(local_t2p_l2083_eb28528119_254)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_256 = local_t2p_l2083_eb28528119_254
                    value_257 = _Cell(value_256)
                    _stmt_stack[-1].append(value_257)
                    value_258 = local_t2p_l2081_91e746e817_241
                    value_259 = _Cell(value_258)
                    _stmt_stack[-1].append(value_259)
                    value_260 = local_t2p_l2082_b133ec412f_248
                    value_261 = _Cell(value_260)
                    _stmt_stack[-1].append(value_261)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_262 = "for (const ["
                            value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_262,))
                            _stmt_stack[-1].append(value_263)
                            value_264 = _Cell(value_263)
                            _stmt_stack[-1].append(value_264)
                            value_265 = local_t2p_l2067_d8eca857ac_18
                            value_266 = _Cell(value_265)
                            _stmt_stack[-1].append(value_266)
                            value_267 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_266)
                            _stmt_stack[-1].append(value_267)
                            value_268 = _Cell(value_267)
                            _stmt_stack[-1].append(value_268)
                            value_269 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_268)
                            _stmt_stack[-1].append(value_269)
                            value_270 = _Cell(value_269)
                            _stmt_stack[-1].append(value_270)
                            value_271 = ", "
                            value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_271,))
                            _stmt_stack[-1].append(value_272)
                            value_273 = _Cell(value_272)
                            _stmt_stack[-1].append(value_273)
                            value_274 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_270, value_273)
                            _stmt_stack[-1].append(value_274)
                            value_275 = _Cell(value_274)
                            _stmt_stack[-1].append(value_275)
                            value_276 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_264, value_275)
                            _stmt_stack[-1].append(value_276)
                            value_277 = _Cell(value_276)
                            _stmt_stack[-1].append(value_277)
                            value_278 = local_t2p_l2068_5377bab668_22
                            value_279 = _Cell(value_278)
                            _stmt_stack[-1].append(value_279)
                            value_280 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_279)
                            _stmt_stack[-1].append(value_280)
                            value_281 = _Cell(value_280)
                            _stmt_stack[-1].append(value_281)
                            value_282 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_281)
                            _stmt_stack[-1].append(value_282)
                            value_283 = _Cell(value_282)
                            _stmt_stack[-1].append(value_283)
                            value_284 = "] of "
                            value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_284,))
                            _stmt_stack[-1].append(value_285)
                            value_286 = _Cell(value_285)
                            _stmt_stack[-1].append(value_286)
                            value_287 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_283, value_286)
                            _stmt_stack[-1].append(value_287)
                            value_288 = _Cell(value_287)
                            _stmt_stack[-1].append(value_288)
                            value_289 = local_t2p_l2064_4787004fb5_6.get()
                            _stmt_stack[-1].append(value_289)
                            value_290 = _Cell(value_289)
                            _stmt_stack[-1].append(value_290)
                            value_291 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_290)
                            _stmt_stack[-1].append(value_291)
                            value_292 = _Cell(value_291)
                            _stmt_stack[-1].append(value_292)
                            value_293 = ") {"
                            value_294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_293,))
                            _stmt_stack[-1].append(value_294)
                            value_295 = _Cell(value_294)
                            _stmt_stack[-1].append(value_295)
                            value_296 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_292, value_295)
                            _stmt_stack[-1].append(value_296)
                            value_297 = _Cell(value_296)
                            _stmt_stack[-1].append(value_297)
                            value_298 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_288, value_297)
                            _stmt_stack[-1].append(value_298)
                            value_299 = _Cell(value_298)
                            _stmt_stack[-1].append(value_299)
                            value_300 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_277, value_299)
                            _stmt_stack[-1].append(value_300)
                            value_301 = _Cell(value_300)
                            _stmt_stack[-1].append(value_301)
                            value_302 = _roots.keep(_Vector([value_301], 1))
                            local_t2p_l2084_d8c24e59da_302 = _roots.bind(_Cell(value_302))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_304 = _roots.keep(local_t2p_l2084_d8c24e59da_302)
                        value_305 = value_304
                    value_306 = _Cell(value_305)
                    _stmt_stack[-1].append(value_306)
                    value_307 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_257, value_259, value_261, value_306)
                    _stmt_stack[-1].append(value_307)
                    value_308 = value_307
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_309 = local_t2p_l2061_8bd6a5e5f5_3.get()
                        local_t2p_l2085_1636a98ccb_309 = value_309
                        _roots.scopes[-1].append(local_t2p_l2085_1636a98ccb_309)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_311 = local_t2p_l2085_1636a98ccb_309
                        value_312 = _Cell(value_311)
                        _stmt_stack[-1].append(value_312)
                        value_313 = "indented"
                        value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_313,))
                        _stmt_stack[-1].append(value_314)
                        value_315 = _Cell(value_314)
                        _stmt_stack[-1].append(value_315)
                        value_316 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_312, value_315)
                        _stmt_stack[-1].append(value_316)
                        local_t2p_l2086_1afdb1e639_316 = value_316
                        _roots.scopes[-1].append(local_t2p_l2086_1afdb1e639_316)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_318 = local_t2p_l2085_1636a98ccb_309
                        value_319 = _Cell(value_318)
                        _stmt_stack[-1].append(value_319)
                        value_320 = local_t2p_l2086_1afdb1e639_316
                        value_321 = _Cell(value_320)
                        _stmt_stack[-1].append(value_321)
                        value_322 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_319, value_321)
                        _stmt_stack[-1].append(value_322)
                        local_t2p_l2087_7ab6240dc0_322 = value_322
                        _roots.scopes[-1].append(local_t2p_l2087_7ab6240dc0_322)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_324 = local_t2p_l2087_7ab6240dc0_322
                    value_325 = _Cell(value_324)
                    _stmt_stack[-1].append(value_325)
                    value_326 = local_t2p_l2085_1636a98ccb_309
                    value_327 = _Cell(value_326)
                    _stmt_stack[-1].append(value_327)
                    value_328 = local_t2p_l2086_1afdb1e639_316
                    value_329 = _Cell(value_328)
                    _stmt_stack[-1].append(value_329)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_330 = _Cell("")
                            _stmt_stack[-1].append(value_330)
                            value_331 = _Cell(1.0)
                            _stmt_stack[-1].append(value_331)
                            value_332 = _Cell("(d) => {\n        const keyOutput = generateCheck(d, ctx, def.keyType, kVar);\n        const valOutput = generateCheck(d, ctx, def.valueType, valVar);\n        d.write(`${outputVar}.set(${keyOutput}, ${valOutput});`);\n    }")
                            _stmt_stack[-1].append(value_332)
                            value_333 = _Cell(False)
                            _stmt_stack[-1].append(value_333)
                            value_334 = _Cell(True)
                            _stmt_stack[-1].append(value_334)
                            value_335 = local_t2p_l2062_97c7cb64ef_4.get()
                            _stmt_stack[-1].append(value_335)
                            value_336 = _Cell(value_335)
                            _stmt_stack[-1].append(value_336)
                            value_337 = local_t2p_l2065_f818bd569b_10
                            value_338 = _Cell(value_337)
                            _stmt_stack[-1].append(value_338)
                            value_339 = local_t2p_l2066_d5a66c5a64_14
                            value_340 = _Cell(value_339)
                            _stmt_stack[-1].append(value_340)
                            value_341 = local_t2p_l2067_d8eca857ac_18
                            value_342 = _Cell(value_341)
                            _stmt_stack[-1].append(value_342)
                            value_343 = local_t2p_l2068_5377bab668_22
                            value_344 = _Cell(value_343)
                            _stmt_stack[-1].append(value_344)
                            def value_345(capture0, capture1, capture2, capture3, capture4):
                                def invoke(argument5, argument6, argument7, argument8):
                                    return unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_a518184216(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                                def clone():
                                    value_346 = capture0.get()
                                    value_347 = _storage._copy_e18b50ad06c684(value_346, True)
                                    value_348 = _Cell(value_347)
                                    value_349 = capture1.get()
                                    value_350 = _Cell(value_349)
                                    value_351 = capture2.get()
                                    value_352 = _Cell(value_351)
                                    value_353 = capture3.get()
                                    value_354 = _Cell(value_353)
                                    value_355 = capture4.get()
                                    value_356 = _Cell(value_355)
                                    return value_345(value_348, value_350, value_352, value_354, value_356)
                                return _Function(unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_a518184216, invoke, clone, state._function_code(unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_a518184216), (state, capture0, capture1, capture2, capture3, capture4,))
                            value_357 = _roots.keep(value_345(value_336, value_338, value_340, value_342, value_344))
                            value_358 = _Cell(value_357)
                            _stmt_stack[-1].append(value_358)
                            value_359 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_330, value_331, value_332, value_333, value_334, value_358)
                            _stmt_stack[-1].append(value_359)
                            value_360 = _Cell(value_359)
                            _stmt_stack[-1].append(value_360)
                            value_361 = _roots.keep(_Vector([value_360], 1))
                            local_t2p_l2088_c9c74dd12a_361 = _roots.bind(_Cell(value_361))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_363 = _roots.keep(local_t2p_l2088_c9c74dd12a_361)
                        value_364 = value_363
                    value_365 = _Cell(value_364)
                    _stmt_stack[-1].append(value_365)
                    value_366 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_325, value_327, value_329, value_365)
                    _stmt_stack[-1].append(value_366)
                    value_367 = value_366
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_368 = local_t2p_l2061_8bd6a5e5f5_3.get()
                        local_t2p_l2089_45b0b1a2e8_368 = value_368
                        _roots.scopes[-1].append(local_t2p_l2089_45b0b1a2e8_368)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_370 = local_t2p_l2089_45b0b1a2e8_368
                        value_371 = _Cell(value_370)
                        _stmt_stack[-1].append(value_371)
                        value_372 = "write"
                        value_373 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_372,))
                        _stmt_stack[-1].append(value_373)
                        value_374 = _Cell(value_373)
                        _stmt_stack[-1].append(value_374)
                        value_375 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_371, value_374)
                        _stmt_stack[-1].append(value_375)
                        local_t2p_l2090_40d09093cb_375 = value_375
                        _roots.scopes[-1].append(local_t2p_l2090_40d09093cb_375)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_377 = local_t2p_l2089_45b0b1a2e8_368
                        value_378 = _Cell(value_377)
                        _stmt_stack[-1].append(value_378)
                        value_379 = local_t2p_l2090_40d09093cb_375
                        value_380 = _Cell(value_379)
                        _stmt_stack[-1].append(value_380)
                        value_381 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_378, value_380)
                        _stmt_stack[-1].append(value_381)
                        local_t2p_l2091_43a546c83e_381 = value_381
                        _roots.scopes[-1].append(local_t2p_l2091_43a546c83e_381)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_383 = local_t2p_l2091_43a546c83e_381
                    value_384 = _Cell(value_383)
                    _stmt_stack[-1].append(value_384)
                    value_385 = local_t2p_l2089_45b0b1a2e8_368
                    value_386 = _Cell(value_385)
                    _stmt_stack[-1].append(value_386)
                    value_387 = local_t2p_l2090_40d09093cb_375
                    value_388 = _Cell(value_387)
                    _stmt_stack[-1].append(value_388)
                    with _roots.heap.scope_context:
                        try:
                            value_389 = "}"
                            value_390 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_389,))
                            value_391 = _Cell(value_390)
                            value_392 = _Vector([value_391], 1)
                            local_t2p_l2092_76ee652a21_392 = _roots.bind(_Cell(value_392))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_394 = _roots.keep(local_t2p_l2092_76ee652a21_392)
                        value_395 = value_394
                    value_396 = _Cell(value_395)
                    _stmt_stack[-1].append(value_396)
                    value_397 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_384, value_386, value_388, value_396)
                    _stmt_stack[-1].append(value_397)
                    value_398 = value_397
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_399 = local_t2p_l2066_d5a66c5a64_14
                value_400 = _Cell(value_399)
                _stmt_stack[-1].append(value_400)
                value_401 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_400)
                _stmt_stack[-1].append(value_401)
                _roots.operands[0].append(value_401)
                return value_401
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_402 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_402)
                return value_402
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4846a223aa = False
def fn____npm_cache_packages_e149b34141797f1bdf_4846a223aa(state, local_t2p_l2408_d4fd08d81c_0, local_t2p_l2409_3809eed3a7_1, local_t2p_l2410_073e2042a6_2, local_t2p_l2411_6b69dab564_3, local_t2p_l2412_688feffcb4_4, local_t2p_l2413_9752f6d49a_5, local_t2p_l2414_3b0b36a685_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4846a223aa"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4846a223aa, unit_232313f05355, unit_2fd2b32da27f, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8b34cb6ffd73, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4846a223aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4846a223aa = True
    with state._heap.frame(state, (local_t2p_l2408_d4fd08d81c_0, local_t2p_l2409_3809eed3a7_1, local_t2p_l2410_073e2042a6_2, local_t2p_l2411_6b69dab564_3, local_t2p_l2412_688feffcb4_4, local_t2p_l2413_9752f6d49a_5, local_t2p_l2414_3b0b36a685_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("out")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2415_94af04defd_10 = value_10
                _roots.scopes[-1].append(local_t2p_l2415_94af04defd_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_12 = local_t2p_l2414_3b0b36a685_6.get()
                                local_t2p_l2416_b193d931da_12 = value_12
                                _roots.scopes[-1].append(local_t2p_l2416_b193d931da_12)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_14 = local_t2p_l2416_b193d931da_12
                            value_15 = value_14.tag
                            value_16 = value_15 == 0
                            value_17 = value_16
                            if not value_16:
                                value_18 = local_t2p_l2416_b193d931da_12
                                value_19 = value_18.tag
                                value_20 = value_19 == 1
                                value_17 = value_20
                            if value_17:
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_22)
                                value_21 = value_22
                            else:
                                value_23 = local_t2p_l2416_b193d931da_12
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell("async")
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                                _stmt_stack[-1].append(value_26)
                                value_21 = value_26
                            value_27 = _roots.keep(value_21)
                        local_t2p_l2417_81cac4db57_27 = _roots.bind(_Cell(value_27))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        while True:
                            try:
                                value_29 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_29:
                                break
                            try:
                                with _roots.heap.statement_context:
                                    value_30 = local_t2p_l2417_81cac4db57_27.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_31)
                                    value_33 = not (value_32)
                                    if value_33:
                                        def value_34():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_35 = local_t2p_l2414_3b0b36a685_6.get()
                                                        local_t2p_l2418_b1236133c1_35 = value_35
                                                        _roots.scopes[-1].append(local_t2p_l2418_b1236133c1_35)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_37 = local_t2p_l2418_b1236133c1_35
                                                    value_38 = value_37.tag
                                                    value_39 = value_38 == 0
                                                    value_40 = value_39
                                                    if not value_39:
                                                        value_41 = local_t2p_l2418_b1236133c1_35
                                                        value_42 = value_41.tag
                                                        value_43 = value_42 == 1
                                                        value_40 = value_43
                                                    if value_40:
                                                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_45)
                                                        value_44 = value_45
                                                    else:
                                                        value_46 = local_t2p_l2418_b1236133c1_35
                                                        value_47 = _Cell(value_46)
                                                        _stmt_stack[-1].append(value_47)
                                                        value_48 = _Cell("direction")
                                                        _stmt_stack[-1].append(value_48)
                                                        value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                                                        _stmt_stack[-1].append(value_49)
                                                        value_44 = value_49
                                                    value_50 = _roots.keep(value_44)
                                                value_51 = _Cell(value_50)
                                                _stmt_stack[-1].append(value_51)
                                                value_52 = "backward"
                                                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                                                _stmt_stack[-1].append(value_53)
                                                value_54 = _Cell(value_53)
                                                _stmt_stack[-1].append(value_54)
                                                value_55 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_51, value_54)
                                                value_56 = value_55
                                                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_56,))
                                                _stmt_stack[-1].append(value_57)
                                                local_t2p_l2417_81cac4db57_27.value = value_57
                                        value_34()
                                    else:
                                        def value_58():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_58()
                                with _roots.heap.statement_context:
                                    value_59 = local_t2p_l2417_81cac4db57_27.get()
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_60)
                                    value_62 = not (value_61)
                                    if value_62:
                                        def value_63():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_64 = local_t2p_l2414_3b0b36a685_6.get()
                                                        local_t2p_l2419_b020fd77bd_64 = value_64
                                                        _roots.scopes[-1].append(local_t2p_l2419_b020fd77bd_64)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_66 = local_t2p_l2419_b020fd77bd_64
                                                    value_67 = value_66.tag
                                                    value_68 = value_67 == 0
                                                    value_69 = value_68
                                                    if not value_68:
                                                        value_70 = local_t2p_l2419_b020fd77bd_64
                                                        value_71 = value_70.tag
                                                        value_72 = value_71 == 1
                                                        value_69 = value_72
                                                    if value_69:
                                                        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_74)
                                                        value_73 = value_74
                                                    else:
                                                        value_75 = local_t2p_l2419_b020fd77bd_64
                                                        value_76 = _Cell(value_75)
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = _Cell("skipChecks")
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_76, value_77)
                                                        _stmt_stack[-1].append(value_78)
                                                        value_73 = value_78
                                                    value_79 = _roots.keep(value_73)
                                                local_t2p_l2417_81cac4db57_27.value = value_79
                                        value_63()
                                    else:
                                        def value_80():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_80()
                                with _roots.heap.statement_context:
                                    value_81 = local_t2p_l2417_81cac4db57_27.get()
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_82)
                                    value_84 = not (value_83)
                                    if value_84:
                                        def value_85():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_86 = local_t2p_l2414_3b0b36a685_6.get()
                                                        local_t2p_l2420_5f8d40f5de_86 = value_86
                                                        _roots.scopes[-1].append(local_t2p_l2420_5f8d40f5de_86)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_88 = local_t2p_l2420_5f8d40f5de_86
                                                    value_89 = value_88.tag
                                                    value_90 = value_89 == 0
                                                    value_91 = value_90
                                                    if not value_90:
                                                        value_92 = local_t2p_l2420_5f8d40f5de_86
                                                        value_93 = value_92.tag
                                                        value_94 = value_93 == 1
                                                        value_91 = value_94
                                                    if value_91:
                                                        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_96)
                                                        value_95 = value_96
                                                    else:
                                                        value_97 = local_t2p_l2420_5f8d40f5de_86
                                                        value_98 = _Cell(value_97)
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = state.global____npm_cache_packages_e149b34141797f1bdf_0652280c1c.get()
                                                        _stmt_stack[-1].append(value_99)
                                                        value_100 = _Cell(value_99)
                                                        _stmt_stack[-1].append(value_100)
                                                        value_101 = _Cell("FALLBACK_FLAG")
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_100, value_101)
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = _Cell(value_102)
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_98, value_103)
                                                        _stmt_stack[-1].append(value_104)
                                                        value_95 = value_104
                                                    value_105 = _roots.keep(value_95)
                                                local_t2p_l2417_81cac4db57_27.value = value_105
                                        value_85()
                                    else:
                                        def value_106():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_106()
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
                    value_107 = local_t2p_l2417_81cac4db57_27.get()
                    _stmt_stack[-1].append(value_107)
                    value_108 = value_107
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_109)
                if value_110:
                    _stmt_stack.append([])
                    try:
                        value_111 = local_t2p_l2409_3809eed3a7_1.get()
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        with _roots.heap.scope_context:
                            try:
                                value_117 = local_t2p_l2413_9752f6d49a_5.get()
                                value_118 = _Cell(value_117)
                                value_119 = local_t2p_l2414_3b0b36a685_6.get()
                                value_120 = _Cell(value_119)
                                value_121 = _Vector([value_118, value_120], 2)
                                local_t2p_l2421_01107d367e_121 = _roots.bind(_Cell(value_121))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_123 = _roots.keep(local_t2p_l2421_01107d367e_121)
                            value_124 = value_123
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell("originalRun")
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(True)
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_114, value_116, value_125, value_126, value_127)
                        _stmt_stack[-1].append(value_128)
                        _roots.operands[0].append(value_128)
                        return value_128
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_129 = local_t2p_l2414_3b0b36a685_6.get()
                        local_t2p_l2422_d11a2ed80d_129 = value_129
                        _roots.scopes[-1].append(local_t2p_l2422_d11a2ed80d_129)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_131 = local_t2p_l2422_d11a2ed80d_129
                    value_132 = _Cell(value_131)
                    _stmt_stack[-1].append(value_132)
                    value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_132)
                    if value_133:
                        value_135 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec.get()
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell("isBackEdge")
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell("isBackEdge")
                        _stmt_stack[-1].append(value_138)
                        value_139 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_136, value_137, value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_143 = local_t2p_l2414_3b0b36a685_6.get()
                                _stmt_stack[-1].append(value_143)
                                value_144 = _Cell(value_143)
                                _stmt_stack[-1].append(value_144)
                                value_145 = local_t2p_l2413_9752f6d49a_5.get()
                                _stmt_stack[-1].append(value_145)
                                value_146 = _Cell(value_145)
                                _stmt_stack[-1].append(value_146)
                                value_147 = _Cell("value")
                                _stmt_stack[-1].append(value_147)
                                value_148 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_146, value_147)
                                _stmt_stack[-1].append(value_148)
                                value_149 = _Cell(value_148)
                                _stmt_stack[-1].append(value_149)
                                value_150 = _roots.keep(_Vector([value_144, value_149], 2))
                                local_t2p_l2423_81d544b1c5_150 = _roots.bind(_Cell(value_150))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_152 = _roots.keep(local_t2p_l2423_81d544b1c5_150)
                            value_153 = value_152
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell("isBackEdge")
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell(True)
                        _stmt_stack[-1].append(value_156)
                        value_157 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_140, value_142, value_154, value_155, value_156)
                        _stmt_stack[-1].append(value_157)
                        value_134 = value_157
                    else:
                        value_158 = local_t2p_l2422_d11a2ed80d_129
                        value_134 = value_158
                    value_159 = _roots.keep(value_134)
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_160)
                if value_161:
                    _stmt_stack.append([])
                    try:
                        value_162 = local_t2p_l2409_3809eed3a7_1.get()
                        _stmt_stack[-1].append(value_162)
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_166)
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        with _roots.heap.scope_context:
                            try:
                                value_168 = local_t2p_l2413_9752f6d49a_5.get()
                                value_169 = _Cell(value_168)
                                value_170 = local_t2p_l2414_3b0b36a685_6.get()
                                value_171 = _Cell(value_170)
                                value_172 = _Vector([value_169, value_171], 2)
                                local_t2p_l2424_712b84b5cb_172 = _roots.bind(_Cell(value_172))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_174 = _roots.keep(local_t2p_l2424_712b84b5cb_172)
                            value_175 = value_174
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell("originalRun")
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell(True)
                        _stmt_stack[-1].append(value_178)
                        value_179 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_165, value_167, value_176, value_177, value_178)
                        _stmt_stack[-1].append(value_179)
                        _roots.operands[0].append(value_179)
                        return value_179
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_180 = local_t2p_l2415_94af04defd_10
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = local_t2p_l2408_d4fd08d81c_0.get()
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_186 = local_t2p_l2413_9752f6d49a_5.get()
                        _stmt_stack[-1].append(value_186)
                        value_187 = _Cell(value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = _Cell("value")
                        _stmt_stack[-1].append(value_188)
                        value_189 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_187, value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        value_191 = _roots.keep(_Vector([value_190], 1))
                        local_t2p_l2425_df8ff3e925_191 = _roots.bind(_Cell(value_191))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_193 = _roots.keep(local_t2p_l2425_df8ff3e925_191)
                    value_194 = value_193
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell("parser")
                _stmt_stack[-1].append(value_196)
                value_197 = _Cell(True)
                _stmt_stack[-1].append(value_197)
                value_198 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_183, value_185, value_195, value_196, value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_181, value_199)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_201 = local_t2p_l2415_94af04defd_10
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_202)
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = state.global____npm_cache_packages_e149b34141797f1bdf_0f80d51e97.get()
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell("INVALID")
                _stmt_stack[-1].append(value_207)
                value_208 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_206, value_207)
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_204, value_209)
                value_211 = not (value_210)
                value_212 = value_211
                value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_212,))
                _stmt_stack[-1].append(value_213)
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_214)
                if value_215:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_216 = local_t2p_l2413_9752f6d49a_5.get()
                                local_t2p_l2426_d559016a14_216 = value_216
                                _roots.scopes[-1].append(local_t2p_l2426_d559016a14_216)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_218 = "value"
                                value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_218,))
                                local_t2p_l2427_473be28c5c_219 = value_219
                                _roots.scopes[-1].append(local_t2p_l2427_473be28c5c_219)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_221 = local_t2p_l2415_94af04defd_10
                                    value_222 = _Cell(value_221)
                                    _stmt_stack[-1].append(value_222)
                                    value_223 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_222)
                                    _stmt_stack[-1].append(value_223)
                                    local_t2p_l2428_80b17c7690_223 = value_223
                                    _roots.scopes[-1].append(local_t2p_l2428_80b17c7690_223)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_225 = local_t2p_l2426_d559016a14_216
                                    value_226 = _Cell(value_225)
                                    _stmt_stack[-1].append(value_226)
                                    value_227 = local_t2p_l2427_473be28c5c_219
                                    value_228 = _Cell(value_227)
                                    _stmt_stack[-1].append(value_228)
                                    value_229 = local_t2p_l2428_80b17c7690_223
                                    value_230 = _Cell(value_229)
                                    _stmt_stack[-1].append(value_230)
                                    value_231 = _Cell(True)
                                    _stmt_stack[-1].append(value_231)
                                    value_232 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_226, value_228, value_230, value_231)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_233 = local_t2p_l2428_80b17c7690_223
                                value_234 = value_233
                            value_235 = _roots.keep(value_234)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_236 = local_t2p_l2413_9752f6d49a_5.get()
                        _roots.operands[0].append(value_236)
                        return value_236
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_237 = local_t2p_l2414_3b0b36a685_6.get()
                _stmt_stack[-1].append(value_237)
                value_238 = _Cell(value_237)
                _stmt_stack[-1].append(value_238)
                value_239 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_238)
                if value_239:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_240 = local_t2p_l2414_3b0b36a685_6.get()
                                local_t2p_l2429_f0a598bf9f_240 = value_240
                                _roots.scopes[-1].append(local_t2p_l2429_f0a598bf9f_240)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_242 = state.global____npm_cache_packages_e149b34141797f1bdf_0652280c1c.get()
                                _stmt_stack[-1].append(value_242)
                                value_243 = _Cell(value_242)
                                _stmt_stack[-1].append(value_243)
                                value_244 = _Cell("FALLBACK_FLAG")
                                _stmt_stack[-1].append(value_244)
                                value_245 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_243, value_244)
                                _stmt_stack[-1].append(value_245)
                                local_t2p_l2430_32489bd4f0_245 = value_245
                                _roots.scopes[-1].append(local_t2p_l2430_32489bd4f0_245)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_247 = True
                                    value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_247,))
                                    local_t2p_l2431_5391f508e6_248 = value_248
                                    _roots.scopes[-1].append(local_t2p_l2431_5391f508e6_248)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_250 = local_t2p_l2429_f0a598bf9f_240
                                    value_251 = _Cell(value_250)
                                    _stmt_stack[-1].append(value_251)
                                    value_252 = local_t2p_l2430_32489bd4f0_245
                                    value_253 = _Cell(value_252)
                                    _stmt_stack[-1].append(value_253)
                                    value_254 = local_t2p_l2431_5391f508e6_248
                                    value_255 = _Cell(value_254)
                                    _stmt_stack[-1].append(value_255)
                                    value_256 = _Cell(True)
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_251, value_253, value_255, value_256)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_258 = local_t2p_l2431_5391f508e6_248
                                value_259 = value_258
                            value_260 = _roots.keep(value_259)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_261 = local_t2p_l2409_3809eed3a7_1.get()
                _stmt_stack[-1].append(value_261)
                value_262 = _Cell(value_261)
                _stmt_stack[-1].append(value_262)
                value_263 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_262)
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell(value_263)
                _stmt_stack[-1].append(value_264)
                value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_265)
                value_266 = _Cell(value_265)
                _stmt_stack[-1].append(value_266)
                with _roots.heap.scope_context:
                    try:
                        value_267 = local_t2p_l2413_9752f6d49a_5.get()
                        value_268 = _Cell(value_267)
                        value_269 = local_t2p_l2414_3b0b36a685_6.get()
                        value_270 = _Cell(value_269)
                        value_271 = _Vector([value_268, value_270], 2)
                        local_t2p_l2432_aefe558300_271 = _roots.bind(_Cell(value_271))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_273 = _roots.keep(local_t2p_l2432_aefe558300_271)
                    value_274 = value_273
                value_275 = _Cell(value_274)
                _stmt_stack[-1].append(value_275)
                value_276 = _Cell("originalRun")
                _stmt_stack[-1].append(value_276)
                value_277 = _Cell(True)
                _stmt_stack[-1].append(value_277)
                value_278 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_264, value_266, value_275, value_276, value_277)
                _stmt_stack[-1].append(value_278)
                _roots.operands[0].append(value_278)
                return value_278
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_279)
                return value_279
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f04bd33750 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f04bd33750(state, local_t2p_l2484_685fbd6362_0, local_t2p_l2485_7e5f9709db_1, local_t2p_l2486_f5e8b2ce39_2, local_t2p_l2487_86a6c07906_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f04bd33750"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f04bd33750, unit_c5fed1039dd5, unit_d68edc6a040f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f04bd33750:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_c as unit_d68edc6a040f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f04bd33750 = True
    with state._heap.frame(state, (local_t2p_l2484_685fbd6362_0, local_t2p_l2485_7e5f9709db_1, local_t2p_l2486_f5e8b2ce39_2, local_t2p_l2487_86a6c07906_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2485_7e5f9709db_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2487_86a6c07906_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2484_685fbd6362_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2487_86a6c07906_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2487_86a6c07906_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2487_86a6c07906_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2487_86a6c07906_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_30267298c5(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7089797e74 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7089797e74(state, local_t2p_l2520_16dbdfcc6a_0, local_t2p_l2521_f60809a409_1, local_t2p_l2522_df9b567791_2, local_t2p_l2523_477ecb10a0_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7089797e74"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7089797e74, unit_b33c606c9e38, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7089797e74:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7089797e74 = True
    with state._heap.frame(state, (local_t2p_l2520_16dbdfcc6a_0, local_t2p_l2521_f60809a409_1, local_t2p_l2522_df9b567791_2, local_t2p_l2523_477ecb10a0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2521_f60809a409_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2523_477ecb10a0_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2520_16dbdfcc6a_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2523_477ecb10a0_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2523_477ecb10a0_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2523_477ecb10a0_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2523_477ecb10a0_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l2523_477ecb10a0_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(4.0)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_099ee375b9(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30, value_35)
                _stmt_stack[-1].append(value_36)
                _roots.operands[0].append(value_36)
                return value_36
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_36ccff0656 = False
def fn____npm_cache_packages_e149b34141797f1bdf_36ccff0656(state, local_t2p_l2524_9910aa2a64_0, local_t2p_l2525_1a196fdb1e_1, local_t2p_l2526_f13d5c309f_2, local_t2p_l2527_17ad3f677e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_36ccff0656"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_36ccff0656, unit_00ad6fb9aff2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_36ccff0656:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_f as unit_00ad6fb9aff2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_36ccff0656 = True
    with state._heap.frame(state, (local_t2p_l2524_9910aa2a64_0, local_t2p_l2525_1a196fdb1e_1, local_t2p_l2526_f13d5c309f_2, local_t2p_l2527_17ad3f677e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2525_1a196fdb1e_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2527_17ad3f677e_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2524_9910aa2a64_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2527_17ad3f677e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2527_17ad3f677e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_2a2d810b05(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0a6d8b604f = False
def fn____npm_cache_packages_e149b34141797f1bdf_0a6d8b604f(state, local_t2p_l2540_b2f77fab54_0, local_t2p_l2541_83c3150047_1, local_t2p_l2542_315eb7567c_2, local_t2p_l2543_a58e259603_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0a6d8b604f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a6d8b604f, unit_c5fed1039dd5, unit_e96060603661
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a6d8b604f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_8 as unit_e96060603661
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a6d8b604f = True
    with state._heap.frame(state, (local_t2p_l2540_b2f77fab54_0, local_t2p_l2541_83c3150047_1, local_t2p_l2542_315eb7567c_2, local_t2p_l2543_a58e259603_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2541_83c3150047_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2543_a58e259603_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2540_b2f77fab54_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2543_a58e259603_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2543_a58e259603_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2543_a58e259603_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2543_a58e259603_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_e45ac7a498(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_014d640ced = False
def fn____npm_cache_packages_e149b34141797f1bdf_014d640ced(state, local_t2p_l2600_2d595c7e9d_0, local_t2p_l2601_3d6a60b0eb_1, local_t2p_l2602_68ee85f8b3_2, local_t2p_l2603_084089738a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_014d640ced"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_014d640ced, unit_932fa0dc201b, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_014d640ced:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_014d640ced = True
    with state._heap.frame(state, (local_t2p_l2600_2d595c7e9d_0, local_t2p_l2601_3d6a60b0eb_1, local_t2p_l2602_68ee85f8b3_2, local_t2p_l2603_084089738a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2601_3d6a60b0eb_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2603_084089738a_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2600_2d595c7e9d_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2603_084089738a_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2603_084089738a_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2603_084089738a_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2603_084089738a_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_8a8341325c(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d6288fc631 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d6288fc631(state, local_t2p_l2660_ddefda8e71_0, local_t2p_l2661_654e6cf3ca_1, local_t2p_l2662_8ee177aea1_2, local_t2p_l2663_5073f6205c_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d6288fc631"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6288fc631, unit_3096248fcb8f, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6288fc631:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_5 as unit_3096248fcb8f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6288fc631 = True
    with state._heap.frame(state, (local_t2p_l2660_ddefda8e71_0, local_t2p_l2661_654e6cf3ca_1, local_t2p_l2662_8ee177aea1_2, local_t2p_l2663_5073f6205c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2661_654e6cf3ca_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2663_5073f6205c_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2660_ddefda8e71_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2663_5073f6205c_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2663_5073f6205c_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2663_5073f6205c_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2663_5073f6205c_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l2663_5073f6205c_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(4.0)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_e7f23f4975(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30, value_35)
                _stmt_stack[-1].append(value_36)
                _roots.operands[0].append(value_36)
                return value_36
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a8166305be = False
def fn____npm_cache_packages_e149b34141797f1bdf_a8166305be(state, local_t2p_l2688_9dd6769180_0, local_t2p_l2689_4888c41ba6_1, local_t2p_l2690_7126d51fa9_2, local_t2p_l2691_ee8c6adba1_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a8166305be"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a8166305be, unit_c5fed1039dd5, unit_d68edc6a040f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a8166305be:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_c as unit_d68edc6a040f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a8166305be = True
    with state._heap.frame(state, (local_t2p_l2688_9dd6769180_0, local_t2p_l2689_4888c41ba6_1, local_t2p_l2690_7126d51fa9_2, local_t2p_l2691_ee8c6adba1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2689_4888c41ba6_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2691_ee8c6adba1_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2688_9dd6769180_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2691_ee8c6adba1_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2691_ee8c6adba1_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_85119a8bca(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cd20ef97ea = False
def fn____npm_cache_packages_e149b34141797f1bdf_cd20ef97ea(state, local_t2p_l3110_03467bd73a_0, local_t2p_l3111_24f8cf993e_1, local_t2p_l3112_0f9e52150b_2, local_t2p_l3113_ef9a7a62f9_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cd20ef97ea"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd20ef97ea, unit_ac73ed8aef22
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd20ef97ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd20ef97ea = True
    with state._heap.frame(state, (local_t2p_l3110_03467bd73a_0, local_t2p_l3111_24f8cf993e_1, local_t2p_l3112_0f9e52150b_2, local_t2p_l3113_ef9a7a62f9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3110_03467bd73a_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("_zod")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("def")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("defaultValue")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_32111be213 = False
def fn____npm_cache_packages_e149b34141797f1bdf_32111be213(state, local_t2p_l3130_8f4c83a7d4_0, local_t2p_l3131_e1b3bfe0e1_1, local_t2p_l3132_f69f176201_2, local_t2p_l3133_a75fd1c092_3, local_t2p_l3134_42be3cc762_4, local_t2p_l3135_f26e03e406_5, local_t2p_l3136_f0667162d2_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_32111be213"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_32111be213, unit_00ad6fb9aff2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_32111be213:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_f as unit_00ad6fb9aff2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_32111be213 = True
    with state._heap.frame(state, (local_t2p_l3130_8f4c83a7d4_0, local_t2p_l3131_e1b3bfe0e1_1, local_t2p_l3132_f69f176201_2, local_t2p_l3133_a75fd1c092_3, local_t2p_l3134_42be3cc762_4, local_t2p_l3135_f26e03e406_5, local_t2p_l3136_f0667162d2_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3130_8f4c83a7d4_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3131_e1b3bfe0e1_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3132_f69f176201_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3136_f0667162d2_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3133_a75fd1c092_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3134_42be3cc762_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l3136_f0667162d2_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_33a52bcd21(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_23b7900bab = False
def fn____npm_cache_packages_e149b34141797f1bdf_23b7900bab(state, local_t2p_l3153_374439c096_0, local_t2p_l3154_7cdae9ef5a_1, local_t2p_l3155_6f830824e2_2, local_t2p_l3156_e573643a58_3, local_t2p_l3157_c341b06b76_4, local_t2p_l3158_8691571d4f_5, local_t2p_l3159_1899719eaf_6, local_t2p_l3160_2ef7bd4e38_7, local_t2p_l3161_8ef69239fd_8, local_t2p_l3162_cce26b36bb_9):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_23b7900bab"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_23b7900bab, unit_8fa2f7a08b7e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_23b7900bab:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_9 as unit_8fa2f7a08b7e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_23b7900bab = True
    with state._heap.frame(state, (local_t2p_l3153_374439c096_0, local_t2p_l3154_7cdae9ef5a_1, local_t2p_l3155_6f830824e2_2, local_t2p_l3156_e573643a58_3, local_t2p_l3157_c341b06b76_4, local_t2p_l3158_8691571d4f_5, local_t2p_l3159_1899719eaf_6, local_t2p_l3160_2ef7bd4e38_7, local_t2p_l3161_8ef69239fd_8, local_t2p_l3162_cce26b36bb_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l3153_374439c096_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3154_7cdae9ef5a_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3155_6f830824e2_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3156_e573643a58_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3157_c341b06b76_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3158_8691571d4f_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l3162_cce26b36bb_9.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l3159_1899719eaf_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l3160_2ef7bd4e38_7.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l3162_cce26b36bb_9.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(0.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_1e88d89784(state, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_33)
                _stmt_stack[-1].append(value_34)
                _roots.operands[0].append(value_34)
                return value_34
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9058dfee3e = False
def fn____npm_cache_packages_e149b34141797f1bdf_9058dfee3e(state, local_t2p_l3326_d331f9726f_0, local_t2p_l3327_91aa1147b3_1, local_t2p_l3328_9ad2bfd0f0_2, local_t2p_l3329_6352c0c9cb_3, local_t2p_l3330_5e325d9e76_4, local_t2p_l3331_e95f03ea3f_5, local_t2p_l3332_52e6bf1c59_6, local_t2p_l3333_71fb1aca8e_7, local_t2p_l3334_6023e9d619_8, local_t2p_l3335_fc2ee58157_9):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9058dfee3e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9058dfee3e, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_d8c8de904049, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9058dfee3e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9058dfee3e = True
    with state._heap.frame(state, (local_t2p_l3326_d331f9726f_0, local_t2p_l3327_91aa1147b3_1, local_t2p_l3328_9ad2bfd0f0_2, local_t2p_l3329_6352c0c9cb_3, local_t2p_l3330_5e325d9e76_4, local_t2p_l3331_e95f03ea3f_5, local_t2p_l3332_52e6bf1c59_6, local_t2p_l3333_71fb1aca8e_7, local_t2p_l3334_6023e9d619_8, local_t2p_l3335_fc2ee58157_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = _Cell("elemOutput")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l3336_39d487ea1c_13 = value_13
                _roots.scopes[-1].append(local_t2p_l3336_39d487ea1c_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_15 = local_t2p_l3335_fc2ee58157_9.get()
                        local_t2p_l3337_33c6651242_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l3337_33c6651242_15)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l3337_33c6651242_15
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = "write"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_18, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l3338_42aff3d467_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l3338_42aff3d467_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l3337_33c6651242_15
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l3338_42aff3d467_22
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_25, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l3339_92be4676c5_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l3339_92be4676c5_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = local_t2p_l3339_92be4676c5_28
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l3337_33c6651242_15
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l3338_42aff3d467_22
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_36 = "const "
                            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l3331_e95f03ea3f_5.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = " = "
                            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_44, value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_38, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = local_t2p_l3327_91aa1147b3_1.get()
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = "["
                            value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_55, value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = local_t2p_l3330_5e325d9e76_4.get()
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = "];"
                            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_66, value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_60, value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_51, value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = _roots.keep(_Vector([value_75], 1))
                            local_t2p_l3340_d54da8f489_76 = _roots.bind(_Cell(value_76))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_78 = _roots.keep(local_t2p_l3340_d54da8f489_76)
                        value_79 = value_78
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    value_81 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_31, value_33, value_35, value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = value_81
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_83 = local_t2p_l3336_39d487ea1c_13
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:11456")
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell("compileChild")
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(4.0)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell("function compileChild(doc, ctx, schema, accessor, needsValue = true) {\n    const contentLen = doc.content.length;\n    const constantCount = ctx.constants.size;\n    const constantCounter = ctx.constantCounter;\n    const varCounter = ctx.varCounter;\n    try {\n        return generateCheck(doc, ctx, schema, accessor, needsValue);\n    }\n    catch (err) {\n        if (!(err instanceof ZodCompileUnsupportedError) || !err.islandable)\n            throw err;\n        doc.content.length = contentLen;\n        if (ctx.constants.size > constantCount) {\n            const trailing = Array.from(ctx.constants.keys()).slice(constantCount);\n            for (const k of trailing)\n                ctx.constants.delete(k);\n        }\n        ctx.constantCounter = constantCounter;\n        ctx.varCounter = varCounter;\n        return emitRuntimeIsland(doc, ctx, schema, accessor);\n    }\n}")
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(True)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(True)
                _stmt_stack[-1].append(value_90)
                def value_91():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_91()
                    return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396), (state, ))
                value_92 = _roots.keep(value_91())
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_85, value_86, value_87, value_88, value_89, value_90, value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_98 = local_t2p_l3335_fc2ee58157_9.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l3326_d331f9726f_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l3328_9ad2bfd0f0_2.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l3331_e95f03ea3f_5.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _roots.keep(_Vector([value_99, value_101, value_105, value_109], 4))
                        local_t2p_l3341_d35751435c_110 = _roots.bind(_Cell(value_110))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_112 = _roots.keep(local_t2p_l3341_d35751435c_110)
                    value_113 = value_112
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell("compileChild")
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(True)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_95, value_97, value_114, value_115, value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_84, value_118)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_120 = local_t2p_l3335_fc2ee58157_9.get()
                        local_t2p_l3342_12ec423b7e_120 = value_120
                        _roots.scopes[-1].append(local_t2p_l3342_12ec423b7e_120)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_122 = local_t2p_l3342_12ec423b7e_120
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = "write"
                        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_123, value_126)
                        _stmt_stack[-1].append(value_127)
                        local_t2p_l3343_17f29730df_127 = value_127
                        _roots.scopes[-1].append(local_t2p_l3343_17f29730df_127)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_129 = local_t2p_l3342_12ec423b7e_120
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = local_t2p_l3343_17f29730df_127
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_130, value_132)
                        _stmt_stack[-1].append(value_133)
                        local_t2p_l3344_46a6be13f7_133 = value_133
                        _roots.scopes[-1].append(local_t2p_l3344_46a6be13f7_133)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_135 = local_t2p_l3344_46a6be13f7_133
                    value_136 = _Cell(value_135)
                    _stmt_stack[-1].append(value_136)
                    value_137 = local_t2p_l3342_12ec423b7e_120
                    value_138 = _Cell(value_137)
                    _stmt_stack[-1].append(value_138)
                    value_139 = local_t2p_l3343_17f29730df_127
                    value_140 = _Cell(value_139)
                    _stmt_stack[-1].append(value_140)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_141 = ""
                            value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
                            _stmt_stack[-1].append(value_142)
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = local_t2p_l3329_6352c0c9cb_3.get()
                            _stmt_stack[-1].append(value_144)
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell(value_148)
                            _stmt_stack[-1].append(value_149)
                            value_150 = "["
                            value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_150,))
                            _stmt_stack[-1].append(value_151)
                            value_152 = _Cell(value_151)
                            _stmt_stack[-1].append(value_152)
                            value_153 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_149, value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = _Cell(value_153)
                            _stmt_stack[-1].append(value_154)
                            value_155 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_143, value_154)
                            _stmt_stack[-1].append(value_155)
                            value_156 = _Cell(value_155)
                            _stmt_stack[-1].append(value_156)
                            value_157 = local_t2p_l3330_5e325d9e76_4.get()
                            _stmt_stack[-1].append(value_157)
                            value_158 = _Cell(value_157)
                            _stmt_stack[-1].append(value_158)
                            value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158)
                            _stmt_stack[-1].append(value_159)
                            value_160 = _Cell(value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = _Cell(value_161)
                            _stmt_stack[-1].append(value_162)
                            value_163 = "] = "
                            value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_163,))
                            _stmt_stack[-1].append(value_164)
                            value_165 = _Cell(value_164)
                            _stmt_stack[-1].append(value_165)
                            value_166 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_162, value_165)
                            _stmt_stack[-1].append(value_166)
                            value_167 = _Cell(value_166)
                            _stmt_stack[-1].append(value_167)
                            value_168 = local_t2p_l3336_39d487ea1c_13
                            value_169 = _Cell(value_168)
                            _stmt_stack[-1].append(value_169)
                            value_170 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_169)
                            _stmt_stack[-1].append(value_170)
                            value_171 = _Cell(value_170)
                            _stmt_stack[-1].append(value_171)
                            value_172 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_171)
                            _stmt_stack[-1].append(value_172)
                            value_173 = _Cell(value_172)
                            _stmt_stack[-1].append(value_173)
                            value_174 = ";"
                            value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
                            _stmt_stack[-1].append(value_175)
                            value_176 = _Cell(value_175)
                            _stmt_stack[-1].append(value_176)
                            value_177 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_173, value_176)
                            _stmt_stack[-1].append(value_177)
                            value_178 = _Cell(value_177)
                            _stmt_stack[-1].append(value_178)
                            value_179 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_167, value_178)
                            _stmt_stack[-1].append(value_179)
                            value_180 = _Cell(value_179)
                            _stmt_stack[-1].append(value_180)
                            value_181 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_156, value_180)
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell(value_181)
                            _stmt_stack[-1].append(value_182)
                            value_183 = _roots.keep(_Vector([value_182], 1))
                            local_t2p_l3345_f8a30502d6_183 = _roots.bind(_Cell(value_183))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_185 = _roots.keep(local_t2p_l3345_f8a30502d6_183)
                        value_186 = value_185
                    value_187 = _Cell(value_186)
                    _stmt_stack[-1].append(value_187)
                    value_188 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_136, value_138, value_140, value_187)
                    _stmt_stack[-1].append(value_188)
                    value_189 = value_188
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_190)
                return value_190
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_551cb1a2f4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_551cb1a2f4(state, local_t2p_l3415_db84b79d22_0, local_t2p_l3416_442bdf858d_1, local_t2p_l3417_de4d0dd0af_2, local_t2p_l3418_bb84134dcd_3, local_t2p_l3419_d000d2b686_4, local_t2p_l3420_a864d23461_5, local_t2p_l3421_74c0d8045e_6, local_t2p_l3422_775086789b_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_551cb1a2f4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_551cb1a2f4, unit_232313f05355, unit_67ea2f6cc884, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_551cb1a2f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_551cb1a2f4 = True
    with state._heap.frame(state, (local_t2p_l3415_db84b79d22_0, local_t2p_l3416_442bdf858d_1, local_t2p_l3417_de4d0dd0af_2, local_t2p_l3418_bb84134dcd_3, local_t2p_l3419_d000d2b686_4, local_t2p_l3420_a864d23461_5, local_t2p_l3421_74c0d8045e_6, local_t2p_l3422_775086789b_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("branchOutput")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l3423_845dd0b560_11 = value_11
                _roots.scopes[-1].append(local_t2p_l3423_845dd0b560_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l3423_845dd0b560_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("generateCheck")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(4.0)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(True)
                _stmt_stack[-1].append(value_20)
                def value_21():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_21()
                    return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
                value_22 = _roots.keep(value_21())
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_15, value_16, value_17, value_18, value_19, value_20, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                with _roots.heap.scope_context:
                    try:
                        value_28 = local_t2p_l3422_775086789b_7.get()
                        value_29 = _Cell(value_28)
                        value_30 = local_t2p_l3415_db84b79d22_0.get()
                        value_31 = _Cell(value_30)
                        value_32 = local_t2p_l3418_bb84134dcd_3.get()
                        value_33 = _Cell(value_32)
                        value_34 = local_t2p_l3416_442bdf858d_1.get()
                        value_35 = _Cell(value_34)
                        value_36 = _Vector([value_29, value_31, value_33, value_35], 4)
                        local_t2p_l3424_d24daca6a5_36 = _roots.bind(_Cell(value_36))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = _roots.keep(local_t2p_l3424_d24daca6a5_36)
                    value_39 = value_38
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("generateCheck")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_25, value_27, value_40, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_46 = local_t2p_l3422_775086789b_7.get()
                        local_t2p_l3425_330ce8f53c_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l3425_330ce8f53c_46)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l3425_330ce8f53c_46
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = "write"
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_49, value_52)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l3426_51c0f60b32_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l3426_51c0f60b32_53)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l3425_330ce8f53c_46
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l3426_51c0f60b32_53
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_56, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l3427_fa9da9f98b_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l3427_fa9da9f98b_59)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = local_t2p_l3427_fa9da9f98b_59
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = local_t2p_l3425_330ce8f53c_46
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l3426_51c0f60b32_53
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_67 = ""
                            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = local_t2p_l3417_de4d0dd0af_2.get()
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_69, value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = " = "
                            value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = local_t2p_l3423_845dd0b560_11
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = ";"
                            value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_86, value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_80, value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_77, value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = _roots.keep(_Vector([value_95], 1))
                            local_t2p_l3428_2a1a751935_96 = _roots.bind(_Cell(value_96))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_98 = _roots.keep(local_t2p_l3428_2a1a751935_96)
                        value_99 = value_98
                    value_100 = _Cell(value_99)
                    _stmt_stack[-1].append(value_100)
                    value_101 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_62, value_64, value_66, value_100)
                    _stmt_stack[-1].append(value_101)
                    value_102 = value_101
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_103)
                return value_103
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_90e5fc1a16 = False
def fn____npm_cache_packages_e149b34141797f1bdf_90e5fc1a16(state, local_t2p_l3471_cc85743ba9_0, local_t2p_l3472_a9e5dc2c64_1, local_t2p_l3473_7292f3eb38_2, local_t2p_l3474_a584154a04_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_90e5fc1a16"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_90e5fc1a16, unit_116b1926e7a0, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_90e5fc1a16:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_6 as unit_116b1926e7a0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_90e5fc1a16 = True
    with state._heap.frame(state, (local_t2p_l3471_cc85743ba9_0, local_t2p_l3472_a9e5dc2c64_1, local_t2p_l3473_7292f3eb38_2, local_t2p_l3474_a584154a04_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3472_a9e5dc2c64_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3474_a584154a04_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3471_cc85743ba9_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3474_a584154a04_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3474_a584154a04_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3474_a584154a04_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l3474_a584154a04_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l3474_a584154a04_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(4.0)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l3474_a584154a04_3.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(5.0)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_f6d86644c9(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30, value_35, value_40)
                _stmt_stack[-1].append(value_41)
                _roots.operands[0].append(value_41)
                return value_41
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_27ca41793a = False
def fn____npm_cache_packages_e149b34141797f1bdf_27ca41793a(state, local_t2p_l3675_fade0ef370_0, local_t2p_l3676_b0de08b962_1, local_t2p_l3677_cc2af31005_2, local_t2p_l3678_ef54f503e0_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_27ca41793a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_27ca41793a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_27ca41793a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_27ca41793a = True
    with state._heap.frame(state, (local_t2p_l3675_fade0ef370_0, local_t2p_l3676_b0de08b962_1, local_t2p_l3677_cc2af31005_2, local_t2p_l3678_ef54f503e0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l3678_ef54f503e0_3.get()
                        local_t2p_l3679_fe9c90829c_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l3679_fe9c90829c_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l3679_fe9c90829c_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = "write"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l3680_bf2fc2cf3b_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l3680_bf2fc2cf3b_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l3679_fe9c90829c_5
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l3680_bf2fc2cf3b_12
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_15, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l3681_bc52da312e_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l3681_bc52da312e_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = local_t2p_l3681_bc52da312e_18
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l3679_fe9c90829c_5
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l3680_bf2fc2cf3b_12
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    with _roots.heap.scope_context:
                        try:
                            value_26 = "const result = inner._zod.run({ value: input, issues: [] }, {});"
                            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                            value_28 = _Cell(value_27)
                            value_29 = _Vector([value_28], 1)
                            local_t2p_l3682_8d0b11c933_29 = _roots.bind(_Cell(value_29))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_31 = _roots.keep(local_t2p_l3682_8d0b11c933_29)
                        value_32 = value_31
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_21, value_23, value_25, value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = value_34
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_36 = local_t2p_l3678_ef54f503e0_3.get()
                        local_t2p_l3683_b82c385235_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l3683_b82c385235_36)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l3683_b82c385235_36
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = "write"
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_39, value_42)
                        _stmt_stack[-1].append(value_43)
                        local_t2p_l3684_4cc038cb64_43 = value_43
                        _roots.scopes[-1].append(local_t2p_l3684_4cc038cb64_43)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l3683_b82c385235_36
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l3684_4cc038cb64_43
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_46, value_48)
                        _stmt_stack[-1].append(value_49)
                        local_t2p_l3685_ddfc131af5_49 = value_49
                        _roots.scopes[-1].append(local_t2p_l3685_ddfc131af5_49)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_51 = local_t2p_l3685_ddfc131af5_49
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = local_t2p_l3683_b82c385235_36
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = local_t2p_l3684_4cc038cb64_43
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    with _roots.heap.scope_context:
                        try:
                            value_57 = "return result.issues.length === 0 ? result.value : INVALID;"
                            value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                            value_59 = _Cell(value_58)
                            value_60 = _Vector([value_59], 1)
                            local_t2p_l3686_d5620d9a93_60 = _roots.bind(_Cell(value_60))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_62 = _roots.keep(local_t2p_l3686_d5620d9a93_60)
                        value_63 = value_62
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_52, value_54, value_56, value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = value_65
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_67)
                return value_67
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e32621ca42 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e32621ca42(state, local_t2p_l3754_1cc061d93d_0, local_t2p_l3755_eeeb5850e9_1, local_t2p_l3756_84c7eec08c_2, local_t2p_l3757_2a1483c944_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e32621ca42"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e32621ca42, unit_71e806ae5b9b, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e32621ca42:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_4 as unit_71e806ae5b9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e32621ca42 = True
    with state._heap.frame(state, (local_t2p_l3754_1cc061d93d_0, local_t2p_l3755_eeeb5850e9_1, local_t2p_l3756_84c7eec08c_2, local_t2p_l3757_2a1483c944_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3755_eeeb5850e9_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3757_2a1483c944_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3754_1cc061d93d_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3757_2a1483c944_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3757_2a1483c944_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3757_2a1483c944_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_07366b4d54(state, value_6, value_8, value_10, value_15, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("PATTERN_IS_COMPLETE")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
