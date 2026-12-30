# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_99ffa7072a = False
def fn____npm_cache_packages_e149b34141797f1bdf_99ffa7072a(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_99ffa7072a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_99ffa7072a, unit_232313f05355, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_99ffa7072a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_99ffa7072a = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_8 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:8138")
                            _stmt_stack[-1].append(value_8)
                            value_9 = _Cell("compileFn")
                            _stmt_stack[-1].append(value_9)
                            value_10 = _Cell(2.0)
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell("function compileFn(schema, options) {\n    // Cycle-breaking is keyed on the parse context, which generated code never receives. `shape` can be a getter that throws (z.pick() with an unrecognized mask key), so treat \"can't tell\" as recursive.\n    let recursive = true;\n    try {\n        recursive = isRecursiveSchema(schema);\n    }\n    catch { }\n    if (recursive) {\n        throw new ZodCompileUnsupportedError(\"a schema whose subtree contains a reference cycle\");\n    }\n    const ctx = {\n        constants: new Map(),\n        constantCounter: 0,\n        varCounter: 0,\n        definite: true,\n    };\n    const doc = new Doc([\"input\"]);\n    const outputAccessor = generateCheck(doc, ctx, schema, \"input\", !options?.assertOnly);\n    // In assert mode a root that built nothing has already returned INVALID on every failure, so reaching the end means valid.\n    doc.write(outputAccessor === null ? `return true;` : `return ${outputAccessor};`);\n    // Build the function with hoisted constants Always include INVALID as the first constant\n    const constantNames = [\"INVALID\", ...ctx.constants.keys()];\n    const constantValues = [INVALID, ...ctx.constants.values()];\n    const code = doc.content.join(\"\\n\");\n    const fullCode = options?.debug\n        ? constantNames.length > 0\n            ? `// Constants: ${constantNames.join(\", \")}\\n${code}`\n            : code\n        : \"\";\n    const F = Function;\n    const factoryCode = `return (input) => {\\n${code}\\n}`;\n    let fn;\n    try {\n        const factory = new F(...constantNames, factoryCode);\n        fn = factory(...constantValues);\n    }\n    catch (err) {\n        // Malformed generated code (or a CSP environment rejecting `new Function`) surfaces as a typed error so the global shim falls back to the runtime instead of crashing with a raw SyntaxError/EvalError.\n        throw new ZodCompileUnsupportedError(`this schema (generated code failed to evaluate: ${err.message})`);\n    }\n    if (options?.debug) {\n        fn.code = fullCode;\n    }\n    fn.definite = ctx.definite;\n    return fn;\n}")
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(True)
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell(True)
                            _stmt_stack[-1].append(value_13)
                            def value_14():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return fn____npm_cache_packages_e149b34141797f1bdf_5e4dd1c6f3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_14()
                                return _Function(fn____npm_cache_packages_e149b34141797f1bdf_5e4dd1c6f3, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_5e4dd1c6f3), (state, ))
                            value_15 = _roots.keep(value_14())
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_8, value_9, value_10, value_11, value_12, value_13, value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_21 = local_t2p_l4_683efe3e44_3.get()
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell(value_21)
                                    _stmt_stack[-1].append(value_22)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_23 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_23)
                                            local_t2p_l6_67104717c4_23 = value_23
                                            _roots.scopes[-1].append(local_t2p_l6_67104717c4_23)
                                        with _roots.heap.statement_context:
                                            value_25 = local_t2p_l6_67104717c4_23
                                            value_26 = _Cell(value_25)
                                            _stmt_stack[-1].append(value_26)
                                            value_27 = _Cell("assertOnly")
                                            _stmt_stack[-1].append(value_27)
                                            value_28 = True
                                            value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_28,))
                                            _stmt_stack[-1].append(value_29)
                                            value_30 = _Cell(value_29)
                                            _stmt_stack[-1].append(value_30)
                                            value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_26, value_27, value_30)
                                        value_32 = local_t2p_l6_67104717c4_23
                                        value_33 = value_32
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _roots.keep(_Vector([value_22, value_34], 2))
                                    local_t2p_l7_cf2c831fd4_35 = _roots.bind(_Cell(value_35))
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
                                value_37 = _roots.keep(local_t2p_l7_cf2c831fd4_35)
                                value_38 = value_37
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell("compileFn")
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(True)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_18, value_20, value_39, value_40, value_41)
                            _stmt_stack[-1].append(value_42)
                            raise _Return(value_42)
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
                                local_t2p_l8_73d7c64049_42 = _roots.bind(_Cell(value_7.value))
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l5_b0cb50bf84_4.get()
                                    _stmt_stack[-1].append(value_44)
                                    raise _Return(value_44)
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
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_45)
                raise _Return(value_45)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b50df63b0a = False
def fn____npm_cache_packages_e149b34141797f1bdf_b50df63b0a(state, local_t2p_l1356_f950d85c5f_0, local_t2p_l1357_64ca0be185_1, local_t2p_l1358_38189c236d_2, local_t2p_l1359_dba9e304f4_3, local_t2p_l1360_d60e91241d_4, local_t2p_l1361_81e2d0bbaa_5, local_t2p_l1362_19ec6714a5_6, local_t2p_l1363_a1cdd80621_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b50df63b0a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b50df63b0a, unit_116b1926e7a0, unit_232313f05355, unit_4d89f1d7a209, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b50df63b0a:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_6 as unit_116b1926e7a0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b50df63b0a = True
    with state._heap.frame(state, (local_t2p_l1356_f950d85c5f_0, local_t2p_l1357_64ca0be185_1, local_t2p_l1358_38189c236d_2, local_t2p_l1359_dba9e304f4_3, local_t2p_l1360_d60e91241d_4, local_t2p_l1361_81e2d0bbaa_5, local_t2p_l1362_19ec6714a5_6, local_t2p_l1363_a1cdd80621_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_9 = local_t2p_l1363_a1cdd80621_7.get()
                        local_t2p_l1364_02d590daf2_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l1364_02d590daf2_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l1364_02d590daf2_9
                    value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_12)
                    value_13 = _storage._equal_e18b50ad06c684(value_11, value_12)
                    if value_13:
                        value_15 = True
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_14 = value_16
                    else:
                        value_17 = local_t2p_l1364_02d590daf2_9
                        value_14 = value_17
                    value_18 = _roots.keep(value_14)
                local_t2p_l1365_b7974e2deb_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1365_b7974e2deb_18)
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
                value_20 = _Cell("def")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l1366_2ccc6e7158_22 = value_22
                _roots.scopes[-1].append(local_t2p_l1366_2ccc6e7158_22)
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
                value_24 = _Cell("outputVar")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l1367_ce48224e42_26 = value_26
                _roots.scopes[-1].append(local_t2p_l1367_ce48224e42_26)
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
                value_28 = local_t2p_l1366_2ccc6e7158_22
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l1361_81e2d0bbaa_5.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("_zod")
                _stmt_stack[-1].append(value_32)
                value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("def")
                _stmt_stack[-1].append(value_35)
                value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_37)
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
                value_39 = local_t2p_l1367_ce48224e42_26
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l1365_b7974e2deb_18
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_42)
                if value_43:
                    value_45 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                    _stmt_stack[-1].append(value_45)
                    value_46 = _Cell("newVar")
                    _stmt_stack[-1].append(value_46)
                    value_47 = _Cell(1.0)
                    _stmt_stack[-1].append(value_47)
                    value_48 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                    _stmt_stack[-1].append(value_48)
                    value_49 = _Cell(True)
                    _stmt_stack[-1].append(value_49)
                    value_50 = _Cell(True)
                    _stmt_stack[-1].append(value_50)
                    def value_51():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_51()
                        return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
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
                        try:
                            value_58 = local_t2p_l1360_d60e91241d_4.get()
                            value_59 = _Cell(value_58)
                            value_60 = _Vector([value_59], 1)
                            local_t2p_l1368_9f37d3b063_60 = _roots.bind(_Cell(value_60))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_62 = _roots.keep(local_t2p_l1368_9f37d3b063_60)
                        value_63 = value_62
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = _Cell("newVar")
                    _stmt_stack[-1].append(value_65)
                    value_66 = _Cell(True)
                    _stmt_stack[-1].append(value_66)
                    value_67 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_55, value_57, value_64, value_65, value_66)
                    _stmt_stack[-1].append(value_67)
                    value_44 = value_67
                else:
                    value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    _stmt_stack[-1].append(value_68)
                    value_44 = value_68
                value_69 = _Cell(value_44)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_69)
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
                value_71 = local_t2p_l1367_ce48224e42_26
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_74)
                if value_75:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_76 = local_t2p_l1359_dba9e304f4_3.get()
                                local_t2p_l1369_e6ab000651_76 = value_76
                                _roots.scopes[-1].append(local_t2p_l1369_e6ab000651_76)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_78 = local_t2p_l1369_e6ab000651_76
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = "write"
                                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
                                _stmt_stack[-1].append(value_81)
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_79, value_82)
                                _stmt_stack[-1].append(value_83)
                                local_t2p_l1370_e51ccdc48c_83 = value_83
                                _roots.scopes[-1].append(local_t2p_l1370_e51ccdc48c_83)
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
                                value_85 = local_t2p_l1369_e6ab000651_76
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = local_t2p_l1370_e51ccdc48c_83
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_86, value_88)
                                _stmt_stack[-1].append(value_89)
                                local_t2p_l1371_3aa010e72e_89 = value_89
                                _roots.scopes[-1].append(local_t2p_l1371_3aa010e72e_89)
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
                            value_91 = local_t2p_l1371_3aa010e72e_89
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = local_t2p_l1369_e6ab000651_76
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = local_t2p_l1370_e51ccdc48c_83
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_97 = "let "
                                    value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_97,))
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = local_t2p_l1367_ce48224e42_26
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = " = null;"
                                    value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_105, value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_99, value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _roots.keep(_Vector([value_112], 1))
                                    local_t2p_l1372_b4130465be_113 = _roots.bind(_Cell(value_113))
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
                                value_115 = _roots.keep(local_t2p_l1372_b4130465be_113)
                                value_116 = value_115
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_92, value_94, value_96, value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = value_118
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
                with _roots.heap.scope_context:
                    try:
                        value_120 = local_t2p_l1359_dba9e304f4_3.get()
                        local_t2p_l1373_3dd7f02064_120 = value_120
                        _roots.scopes[-1].append(local_t2p_l1373_3dd7f02064_120)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_122 = local_t2p_l1373_3dd7f02064_120
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = "write"
                        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_123, value_126)
                        _stmt_stack[-1].append(value_127)
                        local_t2p_l1374_66dc219c2c_127 = value_127
                        _roots.scopes[-1].append(local_t2p_l1374_66dc219c2c_127)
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
                        value_129 = local_t2p_l1373_3dd7f02064_120
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = local_t2p_l1374_66dc219c2c_127
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_130, value_132)
                        _stmt_stack[-1].append(value_133)
                        local_t2p_l1375_ec670c2adc_133 = value_133
                        _roots.scopes[-1].append(local_t2p_l1375_ec670c2adc_133)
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
                    value_135 = local_t2p_l1375_ec670c2adc_133
                    value_136 = _Cell(value_135)
                    _stmt_stack[-1].append(value_136)
                    value_137 = local_t2p_l1373_3dd7f02064_120
                    value_138 = _Cell(value_137)
                    _stmt_stack[-1].append(value_138)
                    value_139 = local_t2p_l1374_66dc219c2c_127
                    value_140 = _Cell(value_139)
                    _stmt_stack[-1].append(value_140)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_141 = "if ("
                            value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
                            _stmt_stack[-1].append(value_142)
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = local_t2p_l1362_19ec6714a5_6.get()
                            _stmt_stack[-1].append(value_144)
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = " !== null) {"
                            value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_148,))
                            _stmt_stack[-1].append(value_149)
                            value_150 = _Cell(value_149)
                            _stmt_stack[-1].append(value_150)
                            value_151 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_147, value_150)
                            _stmt_stack[-1].append(value_151)
                            value_152 = _Cell(value_151)
                            _stmt_stack[-1].append(value_152)
                            value_153 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_143, value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = _Cell(value_153)
                            _stmt_stack[-1].append(value_154)
                            value_155 = _roots.keep(_Vector([value_154], 1))
                            local_t2p_l1376_1843ceeb01_155 = _roots.bind(_Cell(value_155))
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
                        value_157 = _roots.keep(local_t2p_l1376_1843ceeb01_155)
                        value_158 = value_157
                    value_159 = _Cell(value_158)
                    _stmt_stack[-1].append(value_159)
                    value_160 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_136, value_138, value_140, value_159)
                    _stmt_stack[-1].append(value_160)
                    value_161 = value_160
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
                        value_162 = local_t2p_l1359_dba9e304f4_3.get()
                        local_t2p_l1377_36a11e78b3_162 = value_162
                        _roots.scopes[-1].append(local_t2p_l1377_36a11e78b3_162)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_164 = local_t2p_l1377_36a11e78b3_162
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = "indented"
                        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_166,))
                        _stmt_stack[-1].append(value_167)
                        value_168 = _Cell(value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_165, value_168)
                        _stmt_stack[-1].append(value_169)
                        local_t2p_l1378_074fdf6454_169 = value_169
                        _roots.scopes[-1].append(local_t2p_l1378_074fdf6454_169)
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
                        value_171 = local_t2p_l1377_36a11e78b3_162
                        value_172 = _Cell(value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = local_t2p_l1378_074fdf6454_169
                        value_174 = _Cell(value_173)
                        _stmt_stack[-1].append(value_174)
                        value_175 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_172, value_174)
                        _stmt_stack[-1].append(value_175)
                        local_t2p_l1379_4a04cc4616_175 = value_175
                        _roots.scopes[-1].append(local_t2p_l1379_4a04cc4616_175)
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
                    value_177 = local_t2p_l1379_4a04cc4616_175
                    value_178 = _Cell(value_177)
                    _stmt_stack[-1].append(value_178)
                    value_179 = local_t2p_l1377_36a11e78b3_162
                    value_180 = _Cell(value_179)
                    _stmt_stack[-1].append(value_180)
                    value_181 = local_t2p_l1378_074fdf6454_169
                    value_182 = _Cell(value_181)
                    _stmt_stack[-1].append(value_182)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_183 = _Cell("")
                            _stmt_stack[-1].append(value_183)
                            value_184 = _Cell(1.0)
                            _stmt_stack[-1].append(value_184)
                            value_185 = _Cell("(d) => {\n        const innerOutput = generateCheck(d, ctx, def.innerType, accessor, buildsValue);\n        if (outputVar && innerOutput !== null)\n            d.write(`${outputVar} = ${innerOutput};`);\n    }")
                            _stmt_stack[-1].append(value_185)
                            value_186 = _Cell(False)
                            _stmt_stack[-1].append(value_186)
                            value_187 = _Cell(True)
                            _stmt_stack[-1].append(value_187)
                            value_188 = local_t2p_l1360_d60e91241d_4.get()
                            _stmt_stack[-1].append(value_188)
                            value_189 = _Cell(value_188)
                            _stmt_stack[-1].append(value_189)
                            value_190 = local_t2p_l1362_19ec6714a5_6.get()
                            _stmt_stack[-1].append(value_190)
                            value_191 = _Cell(value_190)
                            _stmt_stack[-1].append(value_191)
                            value_192 = local_t2p_l1365_b7974e2deb_18
                            value_193 = _Cell(value_192)
                            _stmt_stack[-1].append(value_193)
                            value_194 = local_t2p_l1366_2ccc6e7158_22
                            value_195 = _Cell(value_194)
                            _stmt_stack[-1].append(value_195)
                            value_196 = local_t2p_l1367_ce48224e42_26
                            value_197 = _Cell(value_196)
                            _stmt_stack[-1].append(value_197)
                            def value_198(capture0, capture1, capture2, capture3, capture4):
                                def invoke(argument5, argument6, argument7, argument8):
                                    return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_f49c26d266(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                                def clone():
                                    value_199 = capture0.get()
                                    value_200 = _storage._copy_e18b50ad06c684(value_199, True)
                                    value_201 = _Cell(value_200)
                                    value_202 = capture1.get()
                                    value_203 = _storage._copy_e18b50ad06c684(value_202, True)
                                    value_204 = _Cell(value_203)
                                    value_205 = capture2.get()
                                    value_206 = _storage._copy_e18b50ad06c684(value_205, True)
                                    value_207 = _Cell(value_206)
                                    value_208 = capture3.get()
                                    value_209 = _Cell(value_208)
                                    value_210 = capture4.get()
                                    value_211 = _Cell(value_210)
                                    return value_198(value_201, value_204, value_207, value_209, value_211)
                                return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_f49c26d266, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_f49c26d266), (state, capture0, capture1, capture2, capture3, capture4,))
                            value_212 = _roots.keep(value_198(value_189, value_191, value_193, value_195, value_197))
                            value_213 = _Cell(value_212)
                            _stmt_stack[-1].append(value_213)
                            value_214 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_183, value_184, value_185, value_186, value_187, value_213)
                            _stmt_stack[-1].append(value_214)
                            value_215 = _Cell(value_214)
                            _stmt_stack[-1].append(value_215)
                            value_216 = _roots.keep(_Vector([value_215], 1))
                            local_t2p_l1380_0cf11bbdad_216 = _roots.bind(_Cell(value_216))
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
                        value_218 = _roots.keep(local_t2p_l1380_0cf11bbdad_216)
                        value_219 = value_218
                    value_220 = _Cell(value_219)
                    _stmt_stack[-1].append(value_220)
                    value_221 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_178, value_180, value_182, value_220)
                    _stmt_stack[-1].append(value_221)
                    value_222 = value_221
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
                        value_223 = local_t2p_l1359_dba9e304f4_3.get()
                        local_t2p_l1381_01a430b33d_223 = value_223
                        _roots.scopes[-1].append(local_t2p_l1381_01a430b33d_223)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_225 = local_t2p_l1381_01a430b33d_223
                        value_226 = _Cell(value_225)
                        _stmt_stack[-1].append(value_226)
                        value_227 = "write"
                        value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_227,))
                        _stmt_stack[-1].append(value_228)
                        value_229 = _Cell(value_228)
                        _stmt_stack[-1].append(value_229)
                        value_230 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_226, value_229)
                        _stmt_stack[-1].append(value_230)
                        local_t2p_l1382_39d7107cdb_230 = value_230
                        _roots.scopes[-1].append(local_t2p_l1382_39d7107cdb_230)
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
                        value_232 = local_t2p_l1381_01a430b33d_223
                        value_233 = _Cell(value_232)
                        _stmt_stack[-1].append(value_233)
                        value_234 = local_t2p_l1382_39d7107cdb_230
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        value_236 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_233, value_235)
                        _stmt_stack[-1].append(value_236)
                        local_t2p_l1383_af411e62a2_236 = value_236
                        _roots.scopes[-1].append(local_t2p_l1383_af411e62a2_236)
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
                    value_238 = local_t2p_l1383_af411e62a2_236
                    value_239 = _Cell(value_238)
                    _stmt_stack[-1].append(value_239)
                    value_240 = local_t2p_l1381_01a430b33d_223
                    value_241 = _Cell(value_240)
                    _stmt_stack[-1].append(value_241)
                    value_242 = local_t2p_l1382_39d7107cdb_230
                    value_243 = _Cell(value_242)
                    _stmt_stack[-1].append(value_243)
                    with _roots.heap.scope_context:
                        try:
                            value_244 = "}"
                            value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_244,))
                            value_246 = _Cell(value_245)
                            value_247 = _Vector([value_246], 1)
                            local_t2p_l1384_fdd4fd397e_247 = _roots.bind(_Cell(value_247))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_249 = _roots.keep(local_t2p_l1384_fdd4fd397e_247)
                        value_250 = value_249
                    value_251 = _Cell(value_250)
                    _stmt_stack[-1].append(value_251)
                    value_252 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_239, value_241, value_243, value_251)
                    _stmt_stack[-1].append(value_252)
                    value_253 = value_252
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
                value_254 = local_t2p_l1367_ce48224e42_26
                value_255 = _Cell(value_254)
                _stmt_stack[-1].append(value_255)
                value_256 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_255)
                _stmt_stack[-1].append(value_256)
                _roots.operands[0].append(value_256)
                return value_256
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
                value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_257)
                return value_257
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_98ca7d3933 = False
def fn____npm_cache_packages_e149b34141797f1bdf_98ca7d3933(state, local_t2p_l1857_e754516cbe_0, local_t2p_l1858_9f52d502c9_1, local_t2p_l1859_4515f94886_2, local_t2p_l1860_88df748d5e_3, local_t2p_l1861_7f3083a11d_4, local_t2p_l1862_6ea945241b_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_98ca7d3933"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_98ca7d3933, unit_232313f05355, unit_27fa1200fdb8, unit_2fd2b32da27f, unit_5f1acd6a945c, unit_8bbb157562b1, unit_932fa0dc201b, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_98ca7d3933:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_98ca7d3933 = True
    with state._heap.frame(state, (local_t2p_l1857_e754516cbe_0, local_t2p_l1858_9f52d502c9_1, local_t2p_l1859_4515f94886_2, local_t2p_l1860_88df748d5e_3, local_t2p_l1861_7f3083a11d_4, local_t2p_l1862_6ea945241b_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1862_6ea945241b_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_8)
                value_10 = value_9
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "string"
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_12, value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = ""
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l1861_7f3083a11d_4.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_23, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = " === "
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_33 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_34)
                                _stmt_stack[-1].append(value_35)
                                local_t2p_l1863_e76151f006_35 = value_35
                                _roots.scopes[-1].append(local_t2p_l1863_e76151f006_35)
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
                                value_37 = local_t2p_l1863_e76151f006_35
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = "esc"
                                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_38, value_41)
                                _stmt_stack[-1].append(value_42)
                                local_t2p_l1864_a067946e3c_42 = value_42
                                _roots.scopes[-1].append(local_t2p_l1864_a067946e3c_42)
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
                                value_44 = local_t2p_l1863_e76151f006_35
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l1864_a067946e3c_42
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_45, value_47)
                                _stmt_stack[-1].append(value_48)
                                local_t2p_l1865_3054ec7dc7_48 = value_48
                                _roots.scopes[-1].append(local_t2p_l1865_3054ec7dc7_48)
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
                            value_50 = local_t2p_l1865_3054ec7dc7_48
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = local_t2p_l1863_e76151f006_35
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l1864_a067946e3c_42
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            with _roots.heap.scope_context:
                                try:
                                    value_56 = local_t2p_l1862_6ea945241b_5.get()
                                    value_57 = _Cell(value_56)
                                    value_58 = _Vector([value_57], 1)
                                    local_t2p_l1866_e0aae943ee_58 = _roots.bind(_Cell(value_58))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_60 = _roots.keep(local_t2p_l1866_e0aae943ee_58)
                                value_61 = value_60
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_51, value_53, value_55, value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = value_63
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = ""
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_67, value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_32, value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_29, value_74)
                        _stmt_stack[-1].append(value_75)
                        raise _Return(value_75)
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
                value_76 = local_t2p_l1862_6ea945241b_5.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_77)
                value_79 = value_78
                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = "number"
                value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_81, value_84)
                value_86 = value_85
                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_86,))
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_88)
                if value_89:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_90 = _Cell("Number")
                                _stmt_stack[-1].append(value_90)
                                value_91 = _Cell(True)
                                _stmt_stack[-1].append(value_91)
                                value_92 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_90, value_91)
                                _stmt_stack[-1].append(value_92)
                                local_t2p_l1867_e9ac9d80de_92 = value_92
                                _roots.scopes[-1].append(local_t2p_l1867_e9ac9d80de_92)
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
                                value_94 = local_t2p_l1867_e9ac9d80de_92
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = "isNaN"
                                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
                                _stmt_stack[-1].append(value_97)
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_95, value_98)
                                _stmt_stack[-1].append(value_99)
                                local_t2p_l1868_f25c87dba6_99 = value_99
                                _roots.scopes[-1].append(local_t2p_l1868_f25c87dba6_99)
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
                                value_101 = local_t2p_l1867_e9ac9d80de_92
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = local_t2p_l1868_f25c87dba6_99
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_102, value_104)
                                _stmt_stack[-1].append(value_105)
                                local_t2p_l1869_cfd063d77a_105 = value_105
                                _roots.scopes[-1].append(local_t2p_l1869_cfd063d77a_105)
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
                            value_107 = local_t2p_l1869_cfd063d77a_105
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = local_t2p_l1867_e9ac9d80de_92
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = local_t2p_l1868_f25c87dba6_99
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            with _roots.heap.scope_context:
                                try:
                                    value_113 = local_t2p_l1862_6ea945241b_5.get()
                                    value_114 = _Cell(value_113)
                                    value_115 = _Vector([value_114], 1)
                                    local_t2p_l1870_dd6130e573_115 = _roots.bind(_Cell(value_115))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_117 = _roots.keep(local_t2p_l1870_dd6130e573_115)
                                value_118 = value_117
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_108, value_110, value_112, value_119)
                            _stmt_stack[-1].append(value_120)
                            value_121 = value_120
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_122)
                        if value_123:
                            _stmt_stack.append([])
                            try:
                                value_124 = "Number.isNaN("
                                value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
                                _stmt_stack[-1].append(value_125)
                                value_126 = _Cell(value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = local_t2p_l1861_7f3083a11d_4.get()
                                _stmt_stack[-1].append(value_127)
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                value_129 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = _Cell(value_129)
                                _stmt_stack[-1].append(value_130)
                                value_131 = ")"
                                value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
                                _stmt_stack[-1].append(value_132)
                                value_133 = _Cell(value_132)
                                _stmt_stack[-1].append(value_133)
                                value_134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_130, value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = _Cell(value_134)
                                _stmt_stack[-1].append(value_135)
                                value_136 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_126, value_135)
                                _stmt_stack[-1].append(value_136)
                                raise _Return(value_136)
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
                        value_137 = ""
                        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = local_t2p_l1861_7f3083a11d_4.get()
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_139, value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = " === "
                        value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_146,))
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = local_t2p_l1862_6ea945241b_5.get()
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = ""
                        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_152, value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_148, value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_145, value_159)
                        _stmt_stack[-1].append(value_160)
                        raise _Return(value_160)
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
                value_161 = local_t2p_l1862_6ea945241b_5.get()
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_162)
                value_164 = value_163
                value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_164,))
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = "boolean"
                value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_167,))
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_166, value_169)
                value_171 = value_170
                value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_171,))
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_173)
                if value_174:
                    _stmt_stack.append([])
                    try:
                        value_175 = ""
                        value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_175,))
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = local_t2p_l1861_7f3083a11d_4.get()
                        _stmt_stack[-1].append(value_178)
                        value_179 = _Cell(value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_177, value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = _Cell(value_182)
                        _stmt_stack[-1].append(value_183)
                        value_184 = " === "
                        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_184,))
                        _stmt_stack[-1].append(value_185)
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = local_t2p_l1862_6ea945241b_5.get()
                        _stmt_stack[-1].append(value_187)
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        value_191 = ""
                        value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_191,))
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_190, value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        value_196 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_186, value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = _Cell(value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_183, value_197)
                        _stmt_stack[-1].append(value_198)
                        raise _Return(value_198)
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
                value_199 = local_t2p_l1862_6ea945241b_5.get()
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell(value_199)
                _stmt_stack[-1].append(value_200)
                value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_200, value_202)
                value_204 = value_203
                value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_204,))
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_206)
                if value_207:
                    _stmt_stack.append([])
                    try:
                        value_208 = ""
                        value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_208,))
                        _stmt_stack[-1].append(value_209)
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = local_t2p_l1861_7f3083a11d_4.get()
                        _stmt_stack[-1].append(value_211)
                        value_212 = _Cell(value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell(value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = " === null"
                        value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
                        _stmt_stack[-1].append(value_216)
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_214, value_217)
                        _stmt_stack[-1].append(value_218)
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_210, value_219)
                        _stmt_stack[-1].append(value_220)
                        raise _Return(value_220)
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
                value_221 = local_t2p_l1862_6ea945241b_5.get()
                _stmt_stack[-1].append(value_221)
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = _Cell("undefined")
                _stmt_stack[-1].append(value_223)
                value_224 = _Cell(True)
                _stmt_stack[-1].append(value_224)
                value_225 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_223, value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = _Cell(value_225)
                _stmt_stack[-1].append(value_226)
                value_227 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_222, value_226)
                value_228 = value_227
                value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_228,))
                _stmt_stack[-1].append(value_229)
                value_230 = _Cell(value_229)
                _stmt_stack[-1].append(value_230)
                value_231 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_230)
                if value_231:
                    _stmt_stack.append([])
                    try:
                        value_232 = ""
                        value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_232,))
                        _stmt_stack[-1].append(value_233)
                        value_234 = _Cell(value_233)
                        _stmt_stack[-1].append(value_234)
                        value_235 = local_t2p_l1861_7f3083a11d_4.get()
                        _stmt_stack[-1].append(value_235)
                        value_236 = _Cell(value_235)
                        _stmt_stack[-1].append(value_236)
                        value_237 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_236)
                        _stmt_stack[-1].append(value_237)
                        value_238 = _Cell(value_237)
                        _stmt_stack[-1].append(value_238)
                        value_239 = " === undefined"
                        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_239,))
                        _stmt_stack[-1].append(value_240)
                        value_241 = _Cell(value_240)
                        _stmt_stack[-1].append(value_241)
                        value_242 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_238, value_241)
                        _stmt_stack[-1].append(value_242)
                        value_243 = _Cell(value_242)
                        _stmt_stack[-1].append(value_243)
                        value_244 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_234, value_243)
                        _stmt_stack[-1].append(value_244)
                        raise _Return(value_244)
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
                value_245 = local_t2p_l1862_6ea945241b_5.get()
                _stmt_stack[-1].append(value_245)
                value_246 = _Cell(value_245)
                _stmt_stack[-1].append(value_246)
                value_247 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_246)
                value_248 = value_247
                value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_248,))
                _stmt_stack[-1].append(value_249)
                value_250 = _Cell(value_249)
                _stmt_stack[-1].append(value_250)
                value_251 = "bigint"
                value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_251,))
                _stmt_stack[-1].append(value_252)
                value_253 = _Cell(value_252)
                _stmt_stack[-1].append(value_253)
                value_254 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_250, value_253)
                value_255 = value_254
                value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_255,))
                _stmt_stack[-1].append(value_256)
                value_257 = _Cell(value_256)
                _stmt_stack[-1].append(value_257)
                value_258 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_257)
                if value_258:
                    _stmt_stack.append([])
                    try:
                        value_259 = ""
                        value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_259,))
                        _stmt_stack[-1].append(value_260)
                        value_261 = _Cell(value_260)
                        _stmt_stack[-1].append(value_261)
                        value_262 = local_t2p_l1861_7f3083a11d_4.get()
                        _stmt_stack[-1].append(value_262)
                        value_263 = _Cell(value_262)
                        _stmt_stack[-1].append(value_263)
                        value_264 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_263)
                        _stmt_stack[-1].append(value_264)
                        value_265 = _Cell(value_264)
                        _stmt_stack[-1].append(value_265)
                        value_266 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_261, value_265)
                        _stmt_stack[-1].append(value_266)
                        value_267 = _Cell(value_266)
                        _stmt_stack[-1].append(value_267)
                        value_268 = " === "
                        value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_268,))
                        _stmt_stack[-1].append(value_269)
                        value_270 = _Cell(value_269)
                        _stmt_stack[-1].append(value_270)
                        value_271 = local_t2p_l1862_6ea945241b_5.get()
                        _stmt_stack[-1].append(value_271)
                        value_272 = _Cell(value_271)
                        _stmt_stack[-1].append(value_272)
                        value_273 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_272)
                        _stmt_stack[-1].append(value_273)
                        value_274 = _Cell(value_273)
                        _stmt_stack[-1].append(value_274)
                        value_275 = "n"
                        value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_275,))
                        _stmt_stack[-1].append(value_276)
                        value_277 = _Cell(value_276)
                        _stmt_stack[-1].append(value_277)
                        value_278 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_274, value_277)
                        _stmt_stack[-1].append(value_278)
                        value_279 = _Cell(value_278)
                        _stmt_stack[-1].append(value_279)
                        value_280 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_270, value_279)
                        _stmt_stack[-1].append(value_280)
                        value_281 = _Cell(value_280)
                        _stmt_stack[-1].append(value_281)
                        value_282 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_267, value_281)
                        _stmt_stack[-1].append(value_282)
                        raise _Return(value_282)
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
                value_283 = local_t2p_l1862_6ea945241b_5.get()
                _stmt_stack[-1].append(value_283)
                value_284 = _Cell(value_283)
                _stmt_stack[-1].append(value_284)
                value_285 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_284)
                value_286 = value_285
                value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_286,))
                _stmt_stack[-1].append(value_287)
                value_288 = _Cell(value_287)
                _stmt_stack[-1].append(value_288)
                value_289 = "symbol"
                value_290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_289,))
                _stmt_stack[-1].append(value_290)
                value_291 = _Cell(value_290)
                _stmt_stack[-1].append(value_291)
                value_292 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_288, value_291)
                value_293 = value_292
                value_294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_293,))
                _stmt_stack[-1].append(value_294)
                value_295 = _Cell(value_294)
                _stmt_stack[-1].append(value_295)
                value_296 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_295)
                if value_296:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_297 = _Cell("symbolConst")
                            _stmt_stack[-1].append(value_297)
                            value_298 = _Cell(False)
                            _stmt_stack[-1].append(value_298)
                            value_299 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_297, value_298)
                            _stmt_stack[-1].append(value_299)
                            local_t2p_l1871_31683406bd_299 = value_299
                            _roots.scopes[-1].append(local_t2p_l1871_31683406bd_299)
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
                            value_301 = local_t2p_l1871_31683406bd_299
                            value_302 = _Cell(value_301)
                            _stmt_stack[-1].append(value_302)
                            value_303 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185")
                            _stmt_stack[-1].append(value_303)
                            value_304 = _Cell("addConstant")
                            _stmt_stack[-1].append(value_304)
                            value_305 = _Cell(2.0)
                            _stmt_stack[-1].append(value_305)
                            value_306 = _Cell("function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}")
                            _stmt_stack[-1].append(value_306)
                            value_307 = _Cell(True)
                            _stmt_stack[-1].append(value_307)
                            value_308 = _Cell(True)
                            _stmt_stack[-1].append(value_308)
                            def value_309():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_309()
                                return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
                            value_310 = _roots.keep(value_309())
                            value_311 = _Cell(value_310)
                            _stmt_stack[-1].append(value_311)
                            value_312 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_303, value_304, value_305, value_306, value_307, value_308, value_311)
                            _stmt_stack[-1].append(value_312)
                            value_313 = _Cell(value_312)
                            _stmt_stack[-1].append(value_313)
                            value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_314)
                            value_315 = _Cell(value_314)
                            _stmt_stack[-1].append(value_315)
                            with _roots.heap.scope_context:
                                try:
                                    value_316 = local_t2p_l1860_88df748d5e_3.get()
                                    value_317 = _Cell(value_316)
                                    value_318 = local_t2p_l1862_6ea945241b_5.get()
                                    value_319 = _Cell(value_318)
                                    value_320 = _Vector([value_317, value_319], 2)
                                    local_t2p_l1872_ea13bd2ce0_320 = _roots.bind(_Cell(value_320))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_322 = _roots.keep(local_t2p_l1872_ea13bd2ce0_320)
                                value_323 = value_322
                            value_324 = _Cell(value_323)
                            _stmt_stack[-1].append(value_324)
                            value_325 = _Cell("addConstant")
                            _stmt_stack[-1].append(value_325)
                            value_326 = _Cell(True)
                            _stmt_stack[-1].append(value_326)
                            value_327 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_313, value_315, value_324, value_325, value_326)
                            _stmt_stack[-1].append(value_327)
                            value_328 = _Cell(value_327)
                            _stmt_stack[-1].append(value_328)
                            value_329 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_302, value_328)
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
                            value_330 = ""
                            value_331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_330,))
                            _stmt_stack[-1].append(value_331)
                            value_332 = _Cell(value_331)
                            _stmt_stack[-1].append(value_332)
                            value_333 = local_t2p_l1861_7f3083a11d_4.get()
                            _stmt_stack[-1].append(value_333)
                            value_334 = _Cell(value_333)
                            _stmt_stack[-1].append(value_334)
                            value_335 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_334)
                            _stmt_stack[-1].append(value_335)
                            value_336 = _Cell(value_335)
                            _stmt_stack[-1].append(value_336)
                            value_337 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_332, value_336)
                            _stmt_stack[-1].append(value_337)
                            value_338 = _Cell(value_337)
                            _stmt_stack[-1].append(value_338)
                            value_339 = " === "
                            value_340 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_339,))
                            _stmt_stack[-1].append(value_340)
                            value_341 = _Cell(value_340)
                            _stmt_stack[-1].append(value_341)
                            value_342 = local_t2p_l1871_31683406bd_299
                            value_343 = _Cell(value_342)
                            _stmt_stack[-1].append(value_343)
                            value_344 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_343)
                            _stmt_stack[-1].append(value_344)
                            value_345 = _Cell(value_344)
                            _stmt_stack[-1].append(value_345)
                            value_346 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_345)
                            _stmt_stack[-1].append(value_346)
                            value_347 = _Cell(value_346)
                            _stmt_stack[-1].append(value_347)
                            value_348 = ""
                            value_349 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_348,))
                            _stmt_stack[-1].append(value_349)
                            value_350 = _Cell(value_349)
                            _stmt_stack[-1].append(value_350)
                            value_351 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_347, value_350)
                            _stmt_stack[-1].append(value_351)
                            value_352 = _Cell(value_351)
                            _stmt_stack[-1].append(value_352)
                            value_353 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_341, value_352)
                            _stmt_stack[-1].append(value_353)
                            value_354 = _Cell(value_353)
                            _stmt_stack[-1].append(value_354)
                            value_355 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_338, value_354)
                            _stmt_stack[-1].append(value_355)
                            raise _Return(value_355)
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
                value_356 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb.get()
                _stmt_stack[-1].append(value_356)
                value_357 = _Cell(value_356)
                _stmt_stack[-1].append(value_357)
                value_358 = _Cell("ZodCompileUnsupportedError")
                _stmt_stack[-1].append(value_358)
                value_359 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_357, value_358)
                _stmt_stack[-1].append(value_359)
                value_360 = _Cell(value_359)
                _stmt_stack[-1].append(value_360)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_361 = "literal discriminator value "
                        value_362 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_361,))
                        _stmt_stack[-1].append(value_362)
                        value_363 = _Cell(value_362)
                        _stmt_stack[-1].append(value_363)
                        value_364 = _Cell("String")
                        _stmt_stack[-1].append(value_364)
                        value_365 = _Cell(True)
                        _stmt_stack[-1].append(value_365)
                        value_366 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_364, value_365)
                        _stmt_stack[-1].append(value_366)
                        value_367 = _Cell(value_366)
                        _stmt_stack[-1].append(value_367)
                        value_368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_368)
                        value_369 = _Cell(value_368)
                        _stmt_stack[-1].append(value_369)
                        with _roots.heap.scope_context:
                            try:
                                value_370 = local_t2p_l1862_6ea945241b_5.get()
                                value_371 = _Cell(value_370)
                                value_372 = _Vector([value_371], 1)
                                local_t2p_l1873_5d89422a0c_372 = _roots.bind(_Cell(value_372))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_374 = _roots.keep(local_t2p_l1873_5d89422a0c_372)
                            value_375 = value_374
                        value_376 = _Cell(value_375)
                        _stmt_stack[-1].append(value_376)
                        value_377 = _Cell("String")
                        _stmt_stack[-1].append(value_377)
                        value_378 = _Cell(True)
                        _stmt_stack[-1].append(value_378)
                        value_379 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_367, value_369, value_376, value_377, value_378)
                        _stmt_stack[-1].append(value_379)
                        value_380 = _Cell(value_379)
                        _stmt_stack[-1].append(value_380)
                        value_381 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_380)
                        _stmt_stack[-1].append(value_381)
                        value_382 = _Cell(value_381)
                        _stmt_stack[-1].append(value_382)
                        value_383 = ""
                        value_384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_383,))
                        _stmt_stack[-1].append(value_384)
                        value_385 = _Cell(value_384)
                        _stmt_stack[-1].append(value_385)
                        value_386 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_382, value_385)
                        _stmt_stack[-1].append(value_386)
                        value_387 = _Cell(value_386)
                        _stmt_stack[-1].append(value_387)
                        value_388 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_363, value_387)
                        _stmt_stack[-1].append(value_388)
                        value_389 = _Cell(value_388)
                        _stmt_stack[-1].append(value_389)
                        value_390 = _roots.keep(_Vector([value_389], 1))
                        local_t2p_l1874_3c5f62cc84_390 = _roots.bind(_Cell(value_390))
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
                    value_392 = _roots.keep(local_t2p_l1874_3c5f62cc84_390)
                    value_393 = value_392
                value_394 = _Cell(value_393)
                _stmt_stack[-1].append(value_394)
                value_395 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_360, value_394)
                _stmt_stack[-1].append(value_395)
                raise _Thrown("_exception_e18b50ad06c684", value_395, True)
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
                value_396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_396)
                raise _Return(value_396)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cb7af9f854 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cb7af9f854(state, local_t2p_l2226_f180f521b0_0, local_t2p_l2227_2bd3d90331_1, local_t2p_l2228_f8682416b5_2, local_t2p_l2229_0b4e5c2943_3, local_t2p_l2230_93866a0b9b_4, local_t2p_l2231_9b2a490b24_5, local_t2p_l2232_404e9e3f0f_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cb7af9f854"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cb7af9f854, unit_232313f05355, unit_2fd2b32da27f, unit_8bbb157562b1, unit_8fa2f7a08b7e, unit_932fa0dc201b, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b0a1f694f5e0, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cb7af9f854:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_9 as unit_8fa2f7a08b7e
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cb7af9f854 = True
    with state._heap.frame(state, (local_t2p_l2226_f180f521b0_0, local_t2p_l2227_2bd3d90331_1, local_t2p_l2228_f8682416b5_2, local_t2p_l2229_0b4e5c2943_3, local_t2p_l2230_93866a0b9b_4, local_t2p_l2231_9b2a490b24_5, local_t2p_l2232_404e9e3f0f_6,)) as _roots:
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
                local_t2p_l2233_2bdeed0a57_10 = value_10
                _roots.scopes[-1].append(local_t2p_l2233_2bdeed0a57_10)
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
                value_12 = local_t2p_l2233_2bdeed0a57_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2231_9b2a490b24_5.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("_zod")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("def")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_21)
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
                value_23 = local_t2p_l2233_2bdeed0a57_10
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("fn")
                _stmt_stack[-1].append(value_27)
                value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_29)
                if value_30:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = _Cell("fnConst")
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(False)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_31, value_32)
                            _stmt_stack[-1].append(value_33)
                            local_t2p_l2234_5f94661316_33 = value_33
                            _roots.scopes[-1].append(local_t2p_l2234_5f94661316_33)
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
                            value_35 = _Cell("throwAsyncConst")
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(False)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_35, value_36)
                            _stmt_stack[-1].append(value_37)
                            local_t2p_l2235_c0d4f60c97_37 = value_37
                            _roots.scopes[-1].append(local_t2p_l2235_c0d4f60c97_37)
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
                            value_39 = _Cell("resVar")
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(False)
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_39, value_40)
                            _stmt_stack[-1].append(value_41)
                            local_t2p_l2236_4678a28fb0_41 = value_41
                            _roots.scopes[-1].append(local_t2p_l2236_4678a28fb0_41)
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
                            value_43 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:87599")
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell("isAsyncFunction")
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(1.0)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell("function isAsyncFunction(fn) {\n    return (typeof fn === \"function\" &&\n        (fn.constructor.name === \"AsyncFunction\" ||\n            fn[Symbol.toStringTag] === \"AsyncFunction\"));\n}")
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(True)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(True)
                            _stmt_stack[-1].append(value_48)
                            def value_49():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_4e526cf501(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_49()
                                return _Function(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_4e526cf501, invoke, clone, state._function_code(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_4e526cf501), (state, ))
                            value_50 = _roots.keep(value_49())
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_43, value_44, value_45, value_46, value_47, value_48, value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_56 = local_t2p_l2233_2bdeed0a57_10
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell("fn")
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_59, value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _roots.keep(_Vector([value_62], 1))
                                    local_t2p_l2237_6750f387a5_63 = _roots.bind(_Cell(value_63))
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
                                value_65 = _roots.keep(local_t2p_l2237_6750f387a5_63)
                                value_66 = value_65
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell("isAsyncFunction")
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(True)
                            _stmt_stack[-1].append(value_69)
                            value_70 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_53, value_55, value_67, value_68, value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_71)
                            if value_72:
                                _stmt_stack.append([])
                                try:
                                    value_73 = state.global____npm_cache_packages_e149b34141797f1bdf_9a949a3422.get()
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell("ZodCompileAsyncError")
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_74, value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_78 = "z.compile: async custom predicates are not supported"
                                            value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
                                            value_80 = _Cell(value_79)
                                            value_81 = _Vector([value_80], 1)
                                            local_t2p_l2238_9b79c57cb6_81 = _roots.bind(_Cell(value_81))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_83 = _roots.keep(local_t2p_l2238_9b79c57cb6_81)
                                        value_84 = value_83
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_77, value_85)
                                    _stmt_stack[-1].append(value_86)
                                    raise _Thrown("_exception_e18b50ad06c684", value_86, True)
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
                            value_87 = local_t2p_l2234_5f94661316_33
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10755")
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell("addUserConstant")
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(2.0)
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell("function addUserConstant(ctx, fn) {\n    ctx.definite = false;\n    return addConstant(ctx, fn);\n}")
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(True)
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(True)
                            _stmt_stack[-1].append(value_94)
                            def value_95():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_95()
                                return _Function(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310, invoke, clone, state._function_code(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310), (state, ))
                            value_96 = _roots.keep(value_95())
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_89, value_90, value_91, value_92, value_93, value_94, value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_102 = local_t2p_l2230_93866a0b9b_4.get()
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = local_t2p_l2233_2bdeed0a57_10
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell("fn")
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_107, value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = _roots.keep(_Vector([value_103, value_110], 2))
                                    local_t2p_l2239_37526dad64_111 = _roots.bind(_Cell(value_111))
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
                                value_113 = _roots.keep(local_t2p_l2239_37526dad64_111)
                                value_114 = value_113
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell("addUserConstant")
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(True)
                            _stmt_stack[-1].append(value_117)
                            value_118 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_99, value_101, value_115, value_116, value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_88, value_119)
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
                            value_121 = local_t2p_l2235_c0d4f60c97_37
                            value_122 = _Cell(value_121)
                            _stmt_stack[-1].append(value_122)
                            value_123 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185")
                            _stmt_stack[-1].append(value_123)
                            value_124 = _Cell("addConstant")
                            _stmt_stack[-1].append(value_124)
                            value_125 = _Cell(2.0)
                            _stmt_stack[-1].append(value_125)
                            value_126 = _Cell("function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}")
                            _stmt_stack[-1].append(value_126)
                            value_127 = _Cell(True)
                            _stmt_stack[-1].append(value_127)
                            value_128 = _Cell(True)
                            _stmt_stack[-1].append(value_128)
                            def value_129():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_129()
                                return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
                            value_130 = _roots.keep(value_129())
                            value_131 = _Cell(value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_123, value_124, value_125, value_126, value_127, value_128, value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_134)
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_136 = local_t2p_l2230_93866a0b9b_4.get()
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = _Cell(value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:24733")
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = _Cell("throwAsync")
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = _Cell("function throwAsync() {\n    throw new $ZodAsyncError();\n}")
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = _Cell(True)
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = _Cell(True)
                                    _stmt_stack[-1].append(value_143)
                                    def value_144():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_6d18ae090b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_144()
                                        return _Function(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_6d18ae090b, invoke, clone, state._function_code(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_6d18ae090b), (state, ))
                                    value_145 = _roots.keep(value_144())
                                    value_146 = _Cell(value_145)
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_138, value_139, value_140, value_141, value_142, value_143, value_146)
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = _Cell(value_147)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = _roots.keep(_Vector([value_137, value_148], 2))
                                    local_t2p_l2240_ef94eb23d6_149 = _roots.bind(_Cell(value_149))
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
                                value_151 = _roots.keep(local_t2p_l2240_ef94eb23d6_149)
                                value_152 = value_151
                            value_153 = _Cell(value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = _Cell("addConstant")
                            _stmt_stack[-1].append(value_154)
                            value_155 = _Cell(True)
                            _stmt_stack[-1].append(value_155)
                            value_156 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_133, value_135, value_153, value_154, value_155)
                            _stmt_stack[-1].append(value_156)
                            value_157 = _Cell(value_156)
                            _stmt_stack[-1].append(value_157)
                            value_158 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_122, value_157)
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
                            value_159 = local_t2p_l2236_4678a28fb0_41
                            value_160 = _Cell(value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                            _stmt_stack[-1].append(value_161)
                            value_162 = _Cell("newVar")
                            _stmt_stack[-1].append(value_162)
                            value_163 = _Cell(1.0)
                            _stmt_stack[-1].append(value_163)
                            value_164 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                            _stmt_stack[-1].append(value_164)
                            value_165 = _Cell(True)
                            _stmt_stack[-1].append(value_165)
                            value_166 = _Cell(True)
                            _stmt_stack[-1].append(value_166)
                            def value_167():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_167()
                                return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                            value_168 = _roots.keep(value_167())
                            value_169 = _Cell(value_168)
                            _stmt_stack[-1].append(value_169)
                            value_170 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_161, value_162, value_163, value_164, value_165, value_166, value_169)
                            _stmt_stack[-1].append(value_170)
                            value_171 = _Cell(value_170)
                            _stmt_stack[-1].append(value_171)
                            value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_172)
                            value_173 = _Cell(value_172)
                            _stmt_stack[-1].append(value_173)
                            with _roots.heap.scope_context:
                                try:
                                    value_174 = local_t2p_l2230_93866a0b9b_4.get()
                                    value_175 = _Cell(value_174)
                                    value_176 = _Vector([value_175], 1)
                                    local_t2p_l2241_fc2f39dc5b_176 = _roots.bind(_Cell(value_176))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_178 = _roots.keep(local_t2p_l2241_fc2f39dc5b_176)
                                value_179 = value_178
                            value_180 = _Cell(value_179)
                            _stmt_stack[-1].append(value_180)
                            value_181 = _Cell("newVar")
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell(True)
                            _stmt_stack[-1].append(value_182)
                            value_183 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_171, value_173, value_180, value_181, value_182)
                            _stmt_stack[-1].append(value_183)
                            value_184 = _Cell(value_183)
                            _stmt_stack[-1].append(value_184)
                            value_185 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_160, value_184)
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
                                    value_186 = local_t2p_l2229_0b4e5c2943_3.get()
                                    local_t2p_l2242_5801068fa5_186 = value_186
                                    _roots.scopes[-1].append(local_t2p_l2242_5801068fa5_186)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_188 = local_t2p_l2242_5801068fa5_186
                                    value_189 = _Cell(value_188)
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = "write"
                                    value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_190,))
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = _Cell(value_191)
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_189, value_192)
                                    _stmt_stack[-1].append(value_193)
                                    local_t2p_l2243_4c84cda429_193 = value_193
                                    _roots.scopes[-1].append(local_t2p_l2243_4c84cda429_193)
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
                                    value_195 = local_t2p_l2242_5801068fa5_186
                                    value_196 = _Cell(value_195)
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = local_t2p_l2243_4c84cda429_193
                                    value_198 = _Cell(value_197)
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_196, value_198)
                                    _stmt_stack[-1].append(value_199)
                                    local_t2p_l2244_fba5a58686_199 = value_199
                                    _roots.scopes[-1].append(local_t2p_l2244_fba5a58686_199)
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
                                value_201 = local_t2p_l2244_fba5a58686_199
                                value_202 = _Cell(value_201)
                                _stmt_stack[-1].append(value_202)
                                value_203 = local_t2p_l2242_5801068fa5_186
                                value_204 = _Cell(value_203)
                                _stmt_stack[-1].append(value_204)
                                value_205 = local_t2p_l2243_4c84cda429_193
                                value_206 = _Cell(value_205)
                                _stmt_stack[-1].append(value_206)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_207 = "const "
                                        value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_207,))
                                        _stmt_stack[-1].append(value_208)
                                        value_209 = _Cell(value_208)
                                        _stmt_stack[-1].append(value_209)
                                        value_210 = local_t2p_l2236_4678a28fb0_41
                                        value_211 = _Cell(value_210)
                                        _stmt_stack[-1].append(value_211)
                                        value_212 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_211)
                                        _stmt_stack[-1].append(value_212)
                                        value_213 = _Cell(value_212)
                                        _stmt_stack[-1].append(value_213)
                                        value_214 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_213)
                                        _stmt_stack[-1].append(value_214)
                                        value_215 = _Cell(value_214)
                                        _stmt_stack[-1].append(value_215)
                                        value_216 = " = "
                                        value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_216,))
                                        _stmt_stack[-1].append(value_217)
                                        value_218 = _Cell(value_217)
                                        _stmt_stack[-1].append(value_218)
                                        value_219 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_215, value_218)
                                        _stmt_stack[-1].append(value_219)
                                        value_220 = _Cell(value_219)
                                        _stmt_stack[-1].append(value_220)
                                        value_221 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_209, value_220)
                                        _stmt_stack[-1].append(value_221)
                                        value_222 = _Cell(value_221)
                                        _stmt_stack[-1].append(value_222)
                                        value_223 = local_t2p_l2234_5f94661316_33
                                        value_224 = _Cell(value_223)
                                        _stmt_stack[-1].append(value_224)
                                        value_225 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_224)
                                        _stmt_stack[-1].append(value_225)
                                        value_226 = _Cell(value_225)
                                        _stmt_stack[-1].append(value_226)
                                        value_227 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_226)
                                        _stmt_stack[-1].append(value_227)
                                        value_228 = _Cell(value_227)
                                        _stmt_stack[-1].append(value_228)
                                        value_229 = "("
                                        value_230 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_229,))
                                        _stmt_stack[-1].append(value_230)
                                        value_231 = _Cell(value_230)
                                        _stmt_stack[-1].append(value_231)
                                        value_232 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_228, value_231)
                                        _stmt_stack[-1].append(value_232)
                                        value_233 = _Cell(value_232)
                                        _stmt_stack[-1].append(value_233)
                                        value_234 = local_t2p_l2232_404e9e3f0f_6.get()
                                        _stmt_stack[-1].append(value_234)
                                        value_235 = _Cell(value_234)
                                        _stmt_stack[-1].append(value_235)
                                        value_236 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_235)
                                        _stmt_stack[-1].append(value_236)
                                        value_237 = _Cell(value_236)
                                        _stmt_stack[-1].append(value_237)
                                        value_238 = ");"
                                        value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_238,))
                                        _stmt_stack[-1].append(value_239)
                                        value_240 = _Cell(value_239)
                                        _stmt_stack[-1].append(value_240)
                                        value_241 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_237, value_240)
                                        _stmt_stack[-1].append(value_241)
                                        value_242 = _Cell(value_241)
                                        _stmt_stack[-1].append(value_242)
                                        value_243 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_233, value_242)
                                        _stmt_stack[-1].append(value_243)
                                        value_244 = _Cell(value_243)
                                        _stmt_stack[-1].append(value_244)
                                        value_245 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_222, value_244)
                                        _stmt_stack[-1].append(value_245)
                                        value_246 = _Cell(value_245)
                                        _stmt_stack[-1].append(value_246)
                                        value_247 = _roots.keep(_Vector([value_246], 1))
                                        local_t2p_l2245_ae922251fc_247 = _roots.bind(_Cell(value_247))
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
                                    value_249 = _roots.keep(local_t2p_l2245_ae922251fc_247)
                                    value_250 = value_249
                                value_251 = _Cell(value_250)
                                _stmt_stack[-1].append(value_251)
                                value_252 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_202, value_204, value_206, value_251)
                                _stmt_stack[-1].append(value_252)
                                value_253 = value_252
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
                                    value_254 = local_t2p_l2229_0b4e5c2943_3.get()
                                    local_t2p_l2246_14a87b5388_254 = value_254
                                    _roots.scopes[-1].append(local_t2p_l2246_14a87b5388_254)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_256 = local_t2p_l2246_14a87b5388_254
                                    value_257 = _Cell(value_256)
                                    _stmt_stack[-1].append(value_257)
                                    value_258 = "write"
                                    value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_258,))
                                    _stmt_stack[-1].append(value_259)
                                    value_260 = _Cell(value_259)
                                    _stmt_stack[-1].append(value_260)
                                    value_261 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_257, value_260)
                                    _stmt_stack[-1].append(value_261)
                                    local_t2p_l2247_5465214602_261 = value_261
                                    _roots.scopes[-1].append(local_t2p_l2247_5465214602_261)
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
                                    value_263 = local_t2p_l2246_14a87b5388_254
                                    value_264 = _Cell(value_263)
                                    _stmt_stack[-1].append(value_264)
                                    value_265 = local_t2p_l2247_5465214602_261
                                    value_266 = _Cell(value_265)
                                    _stmt_stack[-1].append(value_266)
                                    value_267 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_264, value_266)
                                    _stmt_stack[-1].append(value_267)
                                    local_t2p_l2248_74cce6a289_267 = value_267
                                    _roots.scopes[-1].append(local_t2p_l2248_74cce6a289_267)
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
                                value_269 = local_t2p_l2248_74cce6a289_267
                                value_270 = _Cell(value_269)
                                _stmt_stack[-1].append(value_270)
                                value_271 = local_t2p_l2246_14a87b5388_254
                                value_272 = _Cell(value_271)
                                _stmt_stack[-1].append(value_272)
                                value_273 = local_t2p_l2247_5465214602_261
                                value_274 = _Cell(value_273)
                                _stmt_stack[-1].append(value_274)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_275 = "if ("
                                        value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_275,))
                                        _stmt_stack[-1].append(value_276)
                                        value_277 = _Cell(value_276)
                                        _stmt_stack[-1].append(value_277)
                                        value_278 = local_t2p_l2236_4678a28fb0_41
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
                                        value_284 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_277, value_283)
                                        _stmt_stack[-1].append(value_284)
                                        value_285 = _Cell(value_284)
                                        _stmt_stack[-1].append(value_285)
                                        value_286 = " instanceof Promise) "
                                        value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_286,))
                                        _stmt_stack[-1].append(value_287)
                                        value_288 = _Cell(value_287)
                                        _stmt_stack[-1].append(value_288)
                                        value_289 = local_t2p_l2235_c0d4f60c97_37
                                        value_290 = _Cell(value_289)
                                        _stmt_stack[-1].append(value_290)
                                        value_291 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_290)
                                        _stmt_stack[-1].append(value_291)
                                        value_292 = _Cell(value_291)
                                        _stmt_stack[-1].append(value_292)
                                        value_293 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_292)
                                        _stmt_stack[-1].append(value_293)
                                        value_294 = _Cell(value_293)
                                        _stmt_stack[-1].append(value_294)
                                        value_295 = "();"
                                        value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_295,))
                                        _stmt_stack[-1].append(value_296)
                                        value_297 = _Cell(value_296)
                                        _stmt_stack[-1].append(value_297)
                                        value_298 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_294, value_297)
                                        _stmt_stack[-1].append(value_298)
                                        value_299 = _Cell(value_298)
                                        _stmt_stack[-1].append(value_299)
                                        value_300 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_288, value_299)
                                        _stmt_stack[-1].append(value_300)
                                        value_301 = _Cell(value_300)
                                        _stmt_stack[-1].append(value_301)
                                        value_302 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_285, value_301)
                                        _stmt_stack[-1].append(value_302)
                                        value_303 = _Cell(value_302)
                                        _stmt_stack[-1].append(value_303)
                                        value_304 = _roots.keep(_Vector([value_303], 1))
                                        local_t2p_l2249_a7ee77522f_304 = _roots.bind(_Cell(value_304))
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
                                    value_306 = _roots.keep(local_t2p_l2249_a7ee77522f_304)
                                    value_307 = value_306
                                value_308 = _Cell(value_307)
                                _stmt_stack[-1].append(value_308)
                                value_309 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_270, value_272, value_274, value_308)
                                _stmt_stack[-1].append(value_309)
                                value_310 = value_309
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
                                    value_311 = local_t2p_l2229_0b4e5c2943_3.get()
                                    local_t2p_l2250_bc78649bad_311 = value_311
                                    _roots.scopes[-1].append(local_t2p_l2250_bc78649bad_311)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_313 = local_t2p_l2250_bc78649bad_311
                                    value_314 = _Cell(value_313)
                                    _stmt_stack[-1].append(value_314)
                                    value_315 = "write"
                                    value_316 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_315,))
                                    _stmt_stack[-1].append(value_316)
                                    value_317 = _Cell(value_316)
                                    _stmt_stack[-1].append(value_317)
                                    value_318 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_314, value_317)
                                    _stmt_stack[-1].append(value_318)
                                    local_t2p_l2251_949fac3eb5_318 = value_318
                                    _roots.scopes[-1].append(local_t2p_l2251_949fac3eb5_318)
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
                                    value_320 = local_t2p_l2250_bc78649bad_311
                                    value_321 = _Cell(value_320)
                                    _stmt_stack[-1].append(value_321)
                                    value_322 = local_t2p_l2251_949fac3eb5_318
                                    value_323 = _Cell(value_322)
                                    _stmt_stack[-1].append(value_323)
                                    value_324 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_321, value_323)
                                    _stmt_stack[-1].append(value_324)
                                    local_t2p_l2252_a76c7c5586_324 = value_324
                                    _roots.scopes[-1].append(local_t2p_l2252_a76c7c5586_324)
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
                                value_326 = local_t2p_l2252_a76c7c5586_324
                                value_327 = _Cell(value_326)
                                _stmt_stack[-1].append(value_327)
                                value_328 = local_t2p_l2250_bc78649bad_311
                                value_329 = _Cell(value_328)
                                _stmt_stack[-1].append(value_329)
                                value_330 = local_t2p_l2251_949fac3eb5_318
                                value_331 = _Cell(value_330)
                                _stmt_stack[-1].append(value_331)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_332 = "if (!"
                                        value_333 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_332,))
                                        _stmt_stack[-1].append(value_333)
                                        value_334 = _Cell(value_333)
                                        _stmt_stack[-1].append(value_334)
                                        value_335 = local_t2p_l2236_4678a28fb0_41
                                        value_336 = _Cell(value_335)
                                        _stmt_stack[-1].append(value_336)
                                        value_337 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_336)
                                        _stmt_stack[-1].append(value_337)
                                        value_338 = _Cell(value_337)
                                        _stmt_stack[-1].append(value_338)
                                        value_339 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_338)
                                        _stmt_stack[-1].append(value_339)
                                        value_340 = _Cell(value_339)
                                        _stmt_stack[-1].append(value_340)
                                        value_341 = ") return INVALID;"
                                        value_342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_341,))
                                        _stmt_stack[-1].append(value_342)
                                        value_343 = _Cell(value_342)
                                        _stmt_stack[-1].append(value_343)
                                        value_344 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_340, value_343)
                                        _stmt_stack[-1].append(value_344)
                                        value_345 = _Cell(value_344)
                                        _stmt_stack[-1].append(value_345)
                                        value_346 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_334, value_345)
                                        _stmt_stack[-1].append(value_346)
                                        value_347 = _Cell(value_346)
                                        _stmt_stack[-1].append(value_347)
                                        value_348 = _roots.keep(_Vector([value_347], 1))
                                        local_t2p_l2253_3096a5c0b8_348 = _roots.bind(_Cell(value_348))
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
                                    value_350 = _roots.keep(local_t2p_l2253_3096a5c0b8_348)
                                    value_351 = value_350
                                value_352 = _Cell(value_351)
                                _stmt_stack[-1].append(value_352)
                                value_353 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_327, value_329, value_331, value_352)
                                _stmt_stack[-1].append(value_353)
                                value_354 = value_353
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
                    _stmt_stack.append([])
                    try:
                        value_355 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb.get()
                        _stmt_stack[-1].append(value_355)
                        value_356 = _Cell(value_355)
                        _stmt_stack[-1].append(value_356)
                        value_357 = _Cell("ZodCompileUnsupportedError")
                        _stmt_stack[-1].append(value_357)
                        value_358 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_356, value_357)
                        _stmt_stack[-1].append(value_358)
                        value_359 = _Cell(value_358)
                        _stmt_stack[-1].append(value_359)
                        with _roots.heap.scope_context:
                            try:
                                value_360 = "custom schema without a predicate function"
                                value_361 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_360,))
                                value_362 = _Cell(value_361)
                                value_363 = _Vector([value_362], 1)
                                local_t2p_l2254_daef655804_363 = _roots.bind(_Cell(value_363))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_365 = _roots.keep(local_t2p_l2254_daef655804_363)
                            value_366 = value_365
                        value_367 = _Cell(value_366)
                        _stmt_stack[-1].append(value_367)
                        value_368 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_359, value_367)
                        _stmt_stack[-1].append(value_368)
                        raise _Thrown("_exception_e18b50ad06c684", value_368, True)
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
                value_369 = local_t2p_l2232_404e9e3f0f_6.get()
                _stmt_stack[-1].append(value_369)
                raise _Return(value_369)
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
                value_370 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_370)
                raise _Return(value_370)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e5475f0453 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e5475f0453(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e5475f0453"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e5475f0453, unit_00ad6fb9aff2, unit_2fd2b32da27f, unit_5f1acd6a945c, unit_71e806ae5b9b, unit_b33c606c9e38, unit_f8e191a28db2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e5475f0453:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_f as unit_00ad6fb9aff2
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_4 as unit_71e806ae5b9b
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_3 as unit_f8e191a28db2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e5475f0453 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("INVALID")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global____npm_cache_packages_e149b34141797f1bdf_e940a98acd.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("INVALID_521")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_f0e64d67d6(state)
                    def clone():
                        return value_5()
                    return _Function(unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_f0e64d67d6, invoke, clone, state._function_code(unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_f0e64d67d6), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("ZodCompileAsyncError")
                _stmt_stack[-1].append(value_10)
                value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_e940a98acd.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("ZodCompileAsyncError_919")
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke():
                        return unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_090ae70c67(state)
                    def clone():
                        return value_14()
                    return _Function(unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_090ae70c67, invoke, clone, state._function_code(unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_090ae70c67), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_10, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("ZodCompileUnsupportedError")
                _stmt_stack[-1].append(value_19)
                value_20 = state.global____npm_cache_packages_e149b34141797f1bdf_e940a98acd.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("ZodCompileUnsupportedError_1421")
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke():
                        return unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_0bbaf9479f(state)
                    def clone():
                        return value_23()
                    return _Function(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_0bbaf9479f, invoke, clone, state._function_code(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_0bbaf9479f), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_19, value_21, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("compile")
                _stmt_stack[-1].append(value_28)
                value_29 = state.global____npm_cache_packages_e149b34141797f1bdf_e940a98acd.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("compile_2747")
                _stmt_stack[-1].append(value_31)
                def value_32():
                    def invoke():
                        return unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_f9e77e3fbe(state)
                    def clone():
                        return value_32()
                    return _Function(unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_f9e77e3fbe, invoke, clone, state._function_code(unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_f9e77e3fbe), (state, ))
                value_33 = _roots.keep(value_32())
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_28, value_30, value_31, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("withParser")
                _stmt_stack[-1].append(value_37)
                value_38 = state.global____npm_cache_packages_e149b34141797f1bdf_e940a98acd.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("withParser_3950")
                _stmt_stack[-1].append(value_40)
                def value_41():
                    def invoke():
                        return unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_94dee4a443(state)
                    def clone():
                        return value_41()
                    return _Function(unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_94dee4a443, invoke, clone, state._function_code(unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_94dee4a443), (state, ))
                value_42 = _roots.keep(value_41())
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_37, value_39, value_40, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("compileFn")
                _stmt_stack[-1].append(value_46)
                value_47 = state.global____npm_cache_packages_e149b34141797f1bdf_e940a98acd.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("compileFn_8138")
                _stmt_stack[-1].append(value_49)
                def value_50():
                    def invoke():
                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_96fb85fdb7(state)
                    def clone():
                        return value_50()
                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_96fb85fdb7, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_96fb85fdb7), (state, ))
                value_51 = _roots.keep(value_50())
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_46, value_48, value_49, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _roots.keep(_Vector([value_9, value_18, value_27, value_36, value_45, value_54], 6))
                local_t2p_l2358_8bcb59057d_55 = _roots.bind(_Cell(value_55))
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
                value_57 = local_t2p_l2358_8bcb59057d_55
                _roots.operands[0].append(value_57)
                return value_57
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5e4dd1c6f3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5e4dd1c6f3(state, local_t2p_l2396_f7888f7815_0, local_t2p_l2397_41e4c50039_1, local_t2p_l2398_8fbc045fe4_2, local_t2p_l2399_59d403042f_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5e4dd1c6f3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5e4dd1c6f3, unit_b33c606c9e38, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5e4dd1c6f3:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5e4dd1c6f3 = True
    with state._heap.frame(state, (local_t2p_l2396_f7888f7815_0, local_t2p_l2397_41e4c50039_1, local_t2p_l2398_8fbc045fe4_2, local_t2p_l2399_59d403042f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2397_41e4c50039_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2399_59d403042f_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2396_f7888f7815_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2399_59d403042f_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2399_59d403042f_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_0bdf586337(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d0bd2c2137 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d0bd2c2137(state, local_t2p_l2536_8bc1e3e160_0, local_t2p_l2537_b88b4154ab_1, local_t2p_l2538_280bc3d4f9_2, local_t2p_l2539_daa7cef0fa_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d0bd2c2137"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d0bd2c2137, unit_00ad6fb9aff2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d0bd2c2137:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_f as unit_00ad6fb9aff2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d0bd2c2137 = True
    with state._heap.frame(state, (local_t2p_l2536_8bc1e3e160_0, local_t2p_l2537_b88b4154ab_1, local_t2p_l2538_280bc3d4f9_2, local_t2p_l2539_daa7cef0fa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2537_b88b4154ab_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2539_daa7cef0fa_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2536_8bc1e3e160_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2539_daa7cef0fa_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2539_daa7cef0fa_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2539_daa7cef0fa_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2539_daa7cef0fa_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_c31c906f3b(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aa07c31c9e = False
def fn____npm_cache_packages_e149b34141797f1bdf_aa07c31c9e(state, local_t2p_l2616_97124c5666_0, local_t2p_l2617_1742403929_1, local_t2p_l2618_c3eb5c4157_2, local_t2p_l2619_66cc41cc57_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aa07c31c9e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa07c31c9e, unit_c5fed1039dd5, unit_d8c8de904049
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa07c31c9e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa07c31c9e = True
    with state._heap.frame(state, (local_t2p_l2616_97124c5666_0, local_t2p_l2617_1742403929_1, local_t2p_l2618_c3eb5c4157_2, local_t2p_l2619_66cc41cc57_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2617_1742403929_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2619_66cc41cc57_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2616_97124c5666_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2619_66cc41cc57_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2619_66cc41cc57_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2619_66cc41cc57_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2619_66cc41cc57_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_a3f9bdbd4c(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_14ab614d84 = False
def fn____npm_cache_packages_e149b34141797f1bdf_14ab614d84(state, local_t2p_l2796_53cb465322_0, local_t2p_l2797_785b1071ba_1, local_t2p_l2798_e115780eee_2, local_t2p_l2799_5083a3a16b_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_14ab614d84"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_14ab614d84, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_14ab614d84:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_14ab614d84 = True
    with state._heap.frame(state, (local_t2p_l2796_53cb465322_0, local_t2p_l2797_785b1071ba_1, local_t2p_l2798_e115780eee_2, local_t2p_l2799_5083a3a16b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = "k !== "
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l2800_89ff6f3a56_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l2800_89ff6f3a56_10)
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
                        value_12 = local_t2p_l2800_89ff6f3a56_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "esc"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l2801_c641143c4d_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l2801_c641143c4d_17)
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
                        value_19 = local_t2p_l2800_89ff6f3a56_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l2801_c641143c4d_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l2802_7dd8cf4d89_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l2802_7dd8cf4d89_23)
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
                    value_25 = local_t2p_l2802_7dd8cf4d89_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l2800_89ff6f3a56_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l2801_c641143c4d_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l2799_5083a3a16b_3.get()
                            value_32 = _Cell(value_31)
                            value_33 = _Vector([value_32], 1)
                            local_t2p_l2803_0569d49b4d_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l2803_0569d49b4d_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = ""
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_42, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_7, value_47)
                _stmt_stack[-1].append(value_48)
                _roots.operands[0].append(value_48)
                return value_48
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8bf312be4f = False
def fn____npm_cache_packages_e149b34141797f1bdf_8bf312be4f(state, local_t2p_l2891_dcab88f2e5_0, local_t2p_l2892_29ce2b5977_1, local_t2p_l2893_68e7608564_2, local_t2p_l2894_69d91519a4_3, local_t2p_l2895_343d458a8a_4, local_t2p_l2896_f91db88369_5, local_t2p_l2897_7dd120dcba_6, local_t2p_l2898_8ce9f2b924_7, local_t2p_l2899_da4f491e27_8, local_t2p_l2900_6ede755032_9):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8bf312be4f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8bf312be4f, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_d8c8de904049, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8bf312be4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8bf312be4f = True
    with state._heap.frame(state, (local_t2p_l2891_dcab88f2e5_0, local_t2p_l2892_29ce2b5977_1, local_t2p_l2893_68e7608564_2, local_t2p_l2894_69d91519a4_3, local_t2p_l2895_343d458a8a_4, local_t2p_l2896_f91db88369_5, local_t2p_l2897_7dd120dcba_6, local_t2p_l2898_8ce9f2b924_7, local_t2p_l2899_da4f491e27_8, local_t2p_l2900_6ede755032_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_11 = local_t2p_l2900_6ede755032_9.get()
                        local_t2p_l2901_d47f5c823d_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l2901_d47f5c823d_11)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l2901_d47f5c823d_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "write"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l2902_bd0ea40e7b_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l2902_bd0ea40e7b_18)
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
                        value_20 = local_t2p_l2901_d47f5c823d_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l2902_bd0ea40e7b_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l2903_7675bd90fe_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l2903_7675bd90fe_24)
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
                    value_26 = local_t2p_l2903_7675bd90fe_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l2901_d47f5c823d_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l2902_bd0ea40e7b_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = "if (k === \"__proto__\") continue;"
                            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                            value_34 = _Cell(value_33)
                            value_35 = _Vector([value_34], 1)
                            local_t2p_l2904_3277d39b56_35 = _roots.bind(_Cell(value_35))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_37 = _roots.keep(local_t2p_l2904_3277d39b56_35)
                        value_38 = value_37
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = value_40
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
                value_42 = local_t2p_l2896_f91db88369_5.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_45)
                if value_46:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_47 = local_t2p_l2900_6ede755032_9.get()
                                local_t2p_l2905_f27de97a05_47 = value_47
                                _roots.scopes[-1].append(local_t2p_l2905_f27de97a05_47)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_49 = local_t2p_l2905_f27de97a05_47
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = "write"
                                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                                _stmt_stack[-1].append(value_54)
                                local_t2p_l2906_b77548101b_54 = value_54
                                _roots.scopes[-1].append(local_t2p_l2906_b77548101b_54)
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
                                value_56 = local_t2p_l2905_f27de97a05_47
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = local_t2p_l2906_b77548101b_54
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                                _stmt_stack[-1].append(value_60)
                                local_t2p_l2907_8fb35d0450_60 = value_60
                                _roots.scopes[-1].append(local_t2p_l2907_8fb35d0450_60)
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
                            value_62 = local_t2p_l2907_8fb35d0450_60
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = local_t2p_l2905_f27de97a05_47
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = local_t2p_l2906_b77548101b_54
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_68 = "if ("
                                    value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = local_t2p_l2896_f91db88369_5.get()
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = ".has(k)) continue;"
                                    value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_76, value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_70, value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _roots.keep(_Vector([value_83], 1))
                                    local_t2p_l2908_4886336e0d_84 = _roots.bind(_Cell(value_84))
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
                                value_86 = _roots.keep(local_t2p_l2908_4886336e0d_84)
                                value_87 = value_86
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_63, value_65, value_67, value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = value_89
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
                value_91 = local_t2p_l2894_69d91519a4_3.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = "passthrough"
                value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_94, value_97)
                value_99 = value_98
                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_99,))
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_101)
                if value_102:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_103 = local_t2p_l2900_6ede755032_9.get()
                                local_t2p_l2909_b7755bb608_103 = value_103
                                _roots.scopes[-1].append(local_t2p_l2909_b7755bb608_103)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_105 = local_t2p_l2909_b7755bb608_103
                                value_106 = _Cell(value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = "write"
                                value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
                                _stmt_stack[-1].append(value_108)
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_106, value_109)
                                _stmt_stack[-1].append(value_110)
                                local_t2p_l2910_a4bd44e68c_110 = value_110
                                _roots.scopes[-1].append(local_t2p_l2910_a4bd44e68c_110)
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
                                value_112 = local_t2p_l2909_b7755bb608_103
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = local_t2p_l2910_a4bd44e68c_110
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_113, value_115)
                                _stmt_stack[-1].append(value_116)
                                local_t2p_l2911_f55669b6bb_116 = value_116
                                _roots.scopes[-1].append(local_t2p_l2911_f55669b6bb_116)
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
                            value_118 = local_t2p_l2911_f55669b6bb_116
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = local_t2p_l2909_b7755bb608_103
                            value_121 = _Cell(value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = local_t2p_l2910_a4bd44e68c_110
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_124 = ""
                                    value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = local_t2p_l2895_343d458a8a_4.get()
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell(value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell(value_131)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_126, value_132)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = _Cell(value_133)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = "[k] = "
                                    value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_135,))
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = _Cell(value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = local_t2p_l2892_29ce2b5977_1.get()
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_139)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = _Cell(value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = "[k];"
                                    value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_142,))
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = _Cell(value_143)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_141, value_144)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = _Cell(value_145)
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_137, value_146)
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = _Cell(value_147)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_134, value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = _Cell(value_149)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _roots.keep(_Vector([value_150], 1))
                                    local_t2p_l2912_b36d9dfdb2_151 = _roots.bind(_Cell(value_151))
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
                                value_153 = _roots.keep(local_t2p_l2912_b36d9dfdb2_151)
                                value_154 = value_153
                            value_155 = _Cell(value_154)
                            _stmt_stack[-1].append(value_155)
                            value_156 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_119, value_121, value_123, value_155)
                            _stmt_stack[-1].append(value_156)
                            value_157 = value_156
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
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_158 = _Cell("valVar")
                            _stmt_stack[-1].append(value_158)
                            value_159 = _Cell(False)
                            _stmt_stack[-1].append(value_159)
                            value_160 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_158, value_159)
                            _stmt_stack[-1].append(value_160)
                            local_t2p_l2913_c9cf728e16_160 = value_160
                            _roots.scopes[-1].append(local_t2p_l2913_c9cf728e16_160)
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
                            value_162 = _Cell("catchallOut")
                            _stmt_stack[-1].append(value_162)
                            value_163 = _Cell(False)
                            _stmt_stack[-1].append(value_163)
                            value_164 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_162, value_163)
                            _stmt_stack[-1].append(value_164)
                            local_t2p_l2914_77a2e458a7_164 = value_164
                            _roots.scopes[-1].append(local_t2p_l2914_77a2e458a7_164)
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
                            value_166 = local_t2p_l2913_c9cf728e16_160
                            value_167 = _Cell(value_166)
                            _stmt_stack[-1].append(value_167)
                            value_168 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                            _stmt_stack[-1].append(value_168)
                            value_169 = _Cell("newVar")
                            _stmt_stack[-1].append(value_169)
                            value_170 = _Cell(1.0)
                            _stmt_stack[-1].append(value_170)
                            value_171 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                            _stmt_stack[-1].append(value_171)
                            value_172 = _Cell(True)
                            _stmt_stack[-1].append(value_172)
                            value_173 = _Cell(True)
                            _stmt_stack[-1].append(value_173)
                            def value_174():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_174()
                                return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                            value_175 = _roots.keep(value_174())
                            value_176 = _Cell(value_175)
                            _stmt_stack[-1].append(value_176)
                            value_177 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_168, value_169, value_170, value_171, value_172, value_173, value_176)
                            _stmt_stack[-1].append(value_177)
                            value_178 = _Cell(value_177)
                            _stmt_stack[-1].append(value_178)
                            value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_179)
                            value_180 = _Cell(value_179)
                            _stmt_stack[-1].append(value_180)
                            with _roots.heap.scope_context:
                                try:
                                    value_181 = local_t2p_l2891_dcab88f2e5_0.get()
                                    value_182 = _Cell(value_181)
                                    value_183 = _Vector([value_182], 1)
                                    local_t2p_l2915_36d60b393e_183 = _roots.bind(_Cell(value_183))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_185 = _roots.keep(local_t2p_l2915_36d60b393e_183)
                                value_186 = value_185
                            value_187 = _Cell(value_186)
                            _stmt_stack[-1].append(value_187)
                            value_188 = _Cell("newVar")
                            _stmt_stack[-1].append(value_188)
                            value_189 = _Cell(True)
                            _stmt_stack[-1].append(value_189)
                            value_190 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_178, value_180, value_187, value_188, value_189)
                            _stmt_stack[-1].append(value_190)
                            value_191 = _Cell(value_190)
                            _stmt_stack[-1].append(value_191)
                            value_192 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_167, value_191)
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
                                    value_193 = local_t2p_l2900_6ede755032_9.get()
                                    local_t2p_l2916_b1498708fd_193 = value_193
                                    _roots.scopes[-1].append(local_t2p_l2916_b1498708fd_193)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_195 = local_t2p_l2916_b1498708fd_193
                                    value_196 = _Cell(value_195)
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = "write"
                                    value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_197,))
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = _Cell(value_198)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_196, value_199)
                                    _stmt_stack[-1].append(value_200)
                                    local_t2p_l2917_e0050da074_200 = value_200
                                    _roots.scopes[-1].append(local_t2p_l2917_e0050da074_200)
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
                                    value_202 = local_t2p_l2916_b1498708fd_193
                                    value_203 = _Cell(value_202)
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = local_t2p_l2917_e0050da074_200
                                    value_205 = _Cell(value_204)
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_203, value_205)
                                    _stmt_stack[-1].append(value_206)
                                    local_t2p_l2918_61dee35bd0_206 = value_206
                                    _roots.scopes[-1].append(local_t2p_l2918_61dee35bd0_206)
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
                                value_208 = local_t2p_l2918_61dee35bd0_206
                                value_209 = _Cell(value_208)
                                _stmt_stack[-1].append(value_209)
                                value_210 = local_t2p_l2916_b1498708fd_193
                                value_211 = _Cell(value_210)
                                _stmt_stack[-1].append(value_211)
                                value_212 = local_t2p_l2917_e0050da074_200
                                value_213 = _Cell(value_212)
                                _stmt_stack[-1].append(value_213)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_214 = "const "
                                        value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_214,))
                                        _stmt_stack[-1].append(value_215)
                                        value_216 = _Cell(value_215)
                                        _stmt_stack[-1].append(value_216)
                                        value_217 = local_t2p_l2913_c9cf728e16_160
                                        value_218 = _Cell(value_217)
                                        _stmt_stack[-1].append(value_218)
                                        value_219 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_218)
                                        _stmt_stack[-1].append(value_219)
                                        value_220 = _Cell(value_219)
                                        _stmt_stack[-1].append(value_220)
                                        value_221 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_220)
                                        _stmt_stack[-1].append(value_221)
                                        value_222 = _Cell(value_221)
                                        _stmt_stack[-1].append(value_222)
                                        value_223 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_216, value_222)
                                        _stmt_stack[-1].append(value_223)
                                        value_224 = _Cell(value_223)
                                        _stmt_stack[-1].append(value_224)
                                        value_225 = " = "
                                        value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_225,))
                                        _stmt_stack[-1].append(value_226)
                                        value_227 = _Cell(value_226)
                                        _stmt_stack[-1].append(value_227)
                                        value_228 = local_t2p_l2892_29ce2b5977_1.get()
                                        _stmt_stack[-1].append(value_228)
                                        value_229 = _Cell(value_228)
                                        _stmt_stack[-1].append(value_229)
                                        value_230 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_229)
                                        _stmt_stack[-1].append(value_230)
                                        value_231 = _Cell(value_230)
                                        _stmt_stack[-1].append(value_231)
                                        value_232 = "[k];"
                                        value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_232,))
                                        _stmt_stack[-1].append(value_233)
                                        value_234 = _Cell(value_233)
                                        _stmt_stack[-1].append(value_234)
                                        value_235 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_231, value_234)
                                        _stmt_stack[-1].append(value_235)
                                        value_236 = _Cell(value_235)
                                        _stmt_stack[-1].append(value_236)
                                        value_237 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_227, value_236)
                                        _stmt_stack[-1].append(value_237)
                                        value_238 = _Cell(value_237)
                                        _stmt_stack[-1].append(value_238)
                                        value_239 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_224, value_238)
                                        _stmt_stack[-1].append(value_239)
                                        value_240 = _Cell(value_239)
                                        _stmt_stack[-1].append(value_240)
                                        value_241 = _roots.keep(_Vector([value_240], 1))
                                        local_t2p_l2919_b29aa9998b_241 = _roots.bind(_Cell(value_241))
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
                                    value_243 = _roots.keep(local_t2p_l2919_b29aa9998b_241)
                                    value_244 = value_243
                                value_245 = _Cell(value_244)
                                _stmt_stack[-1].append(value_245)
                                value_246 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_209, value_211, value_213, value_245)
                                _stmt_stack[-1].append(value_246)
                                value_247 = value_246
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
                            value_248 = local_t2p_l2914_77a2e458a7_164
                            value_249 = _Cell(value_248)
                            _stmt_stack[-1].append(value_249)
                            value_250 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:11456")
                            _stmt_stack[-1].append(value_250)
                            value_251 = _Cell("compileChild")
                            _stmt_stack[-1].append(value_251)
                            value_252 = _Cell(4.0)
                            _stmt_stack[-1].append(value_252)
                            value_253 = _Cell("function compileChild(doc, ctx, schema, accessor, needsValue = true) {\n    const contentLen = doc.content.length;\n    const constantCount = ctx.constants.size;\n    const constantCounter = ctx.constantCounter;\n    const varCounter = ctx.varCounter;\n    try {\n        return generateCheck(doc, ctx, schema, accessor, needsValue);\n    }\n    catch (err) {\n        if (!(err instanceof ZodCompileUnsupportedError) || !err.islandable)\n            throw err;\n        doc.content.length = contentLen;\n        if (ctx.constants.size > constantCount) {\n            const trailing = Array.from(ctx.constants.keys()).slice(constantCount);\n            for (const k of trailing)\n                ctx.constants.delete(k);\n        }\n        ctx.constantCounter = constantCounter;\n        ctx.varCounter = varCounter;\n        return emitRuntimeIsland(doc, ctx, schema, accessor);\n    }\n}")
                            _stmt_stack[-1].append(value_253)
                            value_254 = _Cell(True)
                            _stmt_stack[-1].append(value_254)
                            value_255 = _Cell(True)
                            _stmt_stack[-1].append(value_255)
                            def value_256():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_256()
                                return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396), (state, ))
                            value_257 = _roots.keep(value_256())
                            value_258 = _Cell(value_257)
                            _stmt_stack[-1].append(value_258)
                            value_259 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_250, value_251, value_252, value_253, value_254, value_255, value_258)
                            _stmt_stack[-1].append(value_259)
                            value_260 = _Cell(value_259)
                            _stmt_stack[-1].append(value_260)
                            value_261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_261)
                            value_262 = _Cell(value_261)
                            _stmt_stack[-1].append(value_262)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_263 = local_t2p_l2900_6ede755032_9.get()
                                    _stmt_stack[-1].append(value_263)
                                    value_264 = _Cell(value_263)
                                    _stmt_stack[-1].append(value_264)
                                    value_265 = local_t2p_l2891_dcab88f2e5_0.get()
                                    _stmt_stack[-1].append(value_265)
                                    value_266 = _Cell(value_265)
                                    _stmt_stack[-1].append(value_266)
                                    value_267 = local_t2p_l2893_68e7608564_2.get()
                                    _stmt_stack[-1].append(value_267)
                                    value_268 = _Cell(value_267)
                                    _stmt_stack[-1].append(value_268)
                                    value_269 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_268)
                                    _stmt_stack[-1].append(value_269)
                                    value_270 = _Cell(value_269)
                                    _stmt_stack[-1].append(value_270)
                                    value_271 = local_t2p_l2913_c9cf728e16_160
                                    value_272 = _Cell(value_271)
                                    _stmt_stack[-1].append(value_272)
                                    value_273 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_272)
                                    _stmt_stack[-1].append(value_273)
                                    value_274 = _Cell(value_273)
                                    _stmt_stack[-1].append(value_274)
                                    value_275 = _roots.keep(_Vector([value_264, value_266, value_270, value_274], 4))
                                    local_t2p_l2920_82316b4fda_275 = _roots.bind(_Cell(value_275))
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
                                value_277 = _roots.keep(local_t2p_l2920_82316b4fda_275)
                                value_278 = value_277
                            value_279 = _Cell(value_278)
                            _stmt_stack[-1].append(value_279)
                            value_280 = _Cell("compileChild")
                            _stmt_stack[-1].append(value_280)
                            value_281 = _Cell(True)
                            _stmt_stack[-1].append(value_281)
                            value_282 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_260, value_262, value_279, value_280, value_281)
                            _stmt_stack[-1].append(value_282)
                            value_283 = _Cell(value_282)
                            _stmt_stack[-1].append(value_283)
                            value_284 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_249, value_283)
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
                                    value_285 = local_t2p_l2900_6ede755032_9.get()
                                    local_t2p_l2921_da523468e0_285 = value_285
                                    _roots.scopes[-1].append(local_t2p_l2921_da523468e0_285)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_287 = local_t2p_l2921_da523468e0_285
                                    value_288 = _Cell(value_287)
                                    _stmt_stack[-1].append(value_288)
                                    value_289 = "write"
                                    value_290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_289,))
                                    _stmt_stack[-1].append(value_290)
                                    value_291 = _Cell(value_290)
                                    _stmt_stack[-1].append(value_291)
                                    value_292 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_288, value_291)
                                    _stmt_stack[-1].append(value_292)
                                    local_t2p_l2922_03dfb49f2b_292 = value_292
                                    _roots.scopes[-1].append(local_t2p_l2922_03dfb49f2b_292)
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
                                    value_294 = local_t2p_l2921_da523468e0_285
                                    value_295 = _Cell(value_294)
                                    _stmt_stack[-1].append(value_295)
                                    value_296 = local_t2p_l2922_03dfb49f2b_292
                                    value_297 = _Cell(value_296)
                                    _stmt_stack[-1].append(value_297)
                                    value_298 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_295, value_297)
                                    _stmt_stack[-1].append(value_298)
                                    local_t2p_l2923_ad271c2979_298 = value_298
                                    _roots.scopes[-1].append(local_t2p_l2923_ad271c2979_298)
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
                                value_300 = local_t2p_l2923_ad271c2979_298
                                value_301 = _Cell(value_300)
                                _stmt_stack[-1].append(value_301)
                                value_302 = local_t2p_l2921_da523468e0_285
                                value_303 = _Cell(value_302)
                                _stmt_stack[-1].append(value_303)
                                value_304 = local_t2p_l2922_03dfb49f2b_292
                                value_305 = _Cell(value_304)
                                _stmt_stack[-1].append(value_305)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_306 = ""
                                        value_307 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_306,))
                                        _stmt_stack[-1].append(value_307)
                                        value_308 = _Cell(value_307)
                                        _stmt_stack[-1].append(value_308)
                                        value_309 = local_t2p_l2895_343d458a8a_4.get()
                                        _stmt_stack[-1].append(value_309)
                                        value_310 = _Cell(value_309)
                                        _stmt_stack[-1].append(value_310)
                                        value_311 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_310)
                                        _stmt_stack[-1].append(value_311)
                                        value_312 = _Cell(value_311)
                                        _stmt_stack[-1].append(value_312)
                                        value_313 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_312)
                                        _stmt_stack[-1].append(value_313)
                                        value_314 = _Cell(value_313)
                                        _stmt_stack[-1].append(value_314)
                                        value_315 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_308, value_314)
                                        _stmt_stack[-1].append(value_315)
                                        value_316 = _Cell(value_315)
                                        _stmt_stack[-1].append(value_316)
                                        value_317 = "[k] = "
                                        value_318 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_317,))
                                        _stmt_stack[-1].append(value_318)
                                        value_319 = _Cell(value_318)
                                        _stmt_stack[-1].append(value_319)
                                        value_320 = local_t2p_l2914_77a2e458a7_164
                                        value_321 = _Cell(value_320)
                                        _stmt_stack[-1].append(value_321)
                                        value_322 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_321)
                                        _stmt_stack[-1].append(value_322)
                                        value_323 = _Cell(value_322)
                                        _stmt_stack[-1].append(value_323)
                                        value_324 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_323)
                                        _stmt_stack[-1].append(value_324)
                                        value_325 = _Cell(value_324)
                                        _stmt_stack[-1].append(value_325)
                                        value_326 = ";"
                                        value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_326,))
                                        _stmt_stack[-1].append(value_327)
                                        value_328 = _Cell(value_327)
                                        _stmt_stack[-1].append(value_328)
                                        value_329 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_325, value_328)
                                        _stmt_stack[-1].append(value_329)
                                        value_330 = _Cell(value_329)
                                        _stmt_stack[-1].append(value_330)
                                        value_331 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_319, value_330)
                                        _stmt_stack[-1].append(value_331)
                                        value_332 = _Cell(value_331)
                                        _stmt_stack[-1].append(value_332)
                                        value_333 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_316, value_332)
                                        _stmt_stack[-1].append(value_333)
                                        value_334 = _Cell(value_333)
                                        _stmt_stack[-1].append(value_334)
                                        value_335 = _roots.keep(_Vector([value_334], 1))
                                        local_t2p_l2924_edf74d251e_335 = _roots.bind(_Cell(value_335))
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
                                    value_337 = _roots.keep(local_t2p_l2924_edf74d251e_335)
                                    value_338 = value_337
                                value_339 = _Cell(value_338)
                                _stmt_stack[-1].append(value_339)
                                value_340 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_301, value_303, value_305, value_339)
                                _stmt_stack[-1].append(value_340)
                                value_341 = value_340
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
                value_342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_342)
                return value_342
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_af1c0e06d3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_af1c0e06d3(state, local_t2p_l2935_618f3a027c_0, local_t2p_l2936_ce54a83376_1, local_t2p_l2937_830ad60c4b_2, local_t2p_l2938_2c4543433e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_af1c0e06d3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_af1c0e06d3, unit_c5fed1039dd5, unit_e96060603661
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_af1c0e06d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_8 as unit_e96060603661
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_af1c0e06d3 = True
    with state._heap.frame(state, (local_t2p_l2935_618f3a027c_0, local_t2p_l2936_ce54a83376_1, local_t2p_l2937_830ad60c4b_2, local_t2p_l2938_2c4543433e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2936_ce54a83376_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2938_2c4543433e_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2935_618f3a027c_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2938_2c4543433e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_9b80afe00f(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_97a5f2acab = False
def fn____npm_cache_packages_e149b34141797f1bdf_97a5f2acab(state, local_t2p_l3687_2ba5ad0a65_0, local_t2p_l3688_073cd97c23_1, local_t2p_l3689_84e1075ce4_2, local_t2p_l3690_f85fe5c0f9_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_97a5f2acab"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_97a5f2acab, unit_444b26dc5b65, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_97a5f2acab:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_b as unit_444b26dc5b65
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_97a5f2acab = True
    with state._heap.frame(state, (local_t2p_l3687_2ba5ad0a65_0, local_t2p_l3688_073cd97c23_1, local_t2p_l3689_84e1075ce4_2, local_t2p_l3690_f85fe5c0f9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3690_f85fe5c0f9_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3687_2ba5ad0a65_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3688_073cd97c23_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3690_f85fe5c0f9_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_27ca41793a(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c2254282b9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c2254282b9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c2254282b9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c2254282b9, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c2254282b9:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c2254282b9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("WHEN_DEFAULTED_CHECKS")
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
