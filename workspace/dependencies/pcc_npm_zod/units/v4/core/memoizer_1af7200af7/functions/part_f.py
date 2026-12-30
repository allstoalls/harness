# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_dcba08dbd0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_dcba08dbd0(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dcba08dbd0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dcba08dbd0, unit_0901f13d1704, unit_232313f05355, unit_2b68c174cbd6, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_7f73d511dcbf, unit_8b34cb6ffd73, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_dd267c808d1e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dcba08dbd0:
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_b as unit_0901f13d1704
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_7 as unit_2b68c174cbd6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_9 as unit_7f73d511dcbf
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_e as unit_dd267c808d1e
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dcba08dbd0 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_374c6076d6
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodCyclicError", False, True)
        local_t2p_l152_3241db987f_2 = value_2
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        local_t2p_l153_32630c5be0_4 = value_4
        value_6 = local_t2p_l152_3241db987f_2
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l153_32630c5be0_4
        value_9 = _Cell(value_8)
        def value_10(capture0, capture1):
            def invoke(argument2, argument3, argument4):
                return unit_0901f13d1704.fn____npm_cache_packages_e149b34141797f1bdf_d62fc4125b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                value_13 = capture1._value if not capture1._state else capture1.get()
                value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                value_15 = _Cell(value_14)
                return value_10(value_12, value_15)
            return _Function(unit_0901f13d1704.fn____npm_cache_packages_e149b34141797f1bdf_d62fc4125b, invoke, clone, state._function_code(unit_0901f13d1704.fn____npm_cache_packages_e149b34141797f1bdf_d62fc4125b), (state, capture0, capture1,))
        value_16 = value_10(value_7, value_9)
        value_17 = local_t2p_l153_32630c5be0_4
        value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_ed5bc98dac(state, "$ZodCyclicError", value_16, value_17, True)
        local_t2p_l154_d6377fcd0c_18 = value_18
        value_20 = local_t2p_l154_d6377fcd0c_18
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "prototype", True)
        local_t2p_l155_a896252f35_21 = value_21
        value_23 = local_t2p_l152_3241db987f_2
        value_24 = local_t2p_l154_d6377fcd0c_18
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_23, value_24, True)
        value_26 = local_t2p_l154_d6377fcd0c_18
        value_27 = value_26
        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_27, True)
        value_29 = state.global____npm_cache_packages_e149b34141797f1bdf_8b7296fc35
        value_29 = value_29._value if not value_29._state else value_29.get()
        value_30 = "~memo"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_31, True)
        value_33 = state.global____npm_cache_packages_e149b34141797f1bdf_8bfef3d2e9
        value_33 = value_33._value if not value_33._state else value_33.get()
        value_34 = _Vector([], 0)
        local_t2p_l156_cfe87aebb9_34 = _Cell(value_34)
        value_36 = local_t2p_l156_cfe87aebb9_34
        value_37 = value_36
        value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_37, True)
        value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_33, value_38, True)
        value_40 = state.global____npm_cache_packages_e149b34141797f1bdf_5331ee6b05
        value_40 = value_40._value if not value_40._state else value_40.get()
        value_41 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "WeakMap", True, True)
        value_42 = _Vector([], 0)
        local_t2p_l157_50fb04dc1b_42 = _Cell(value_42)
        value_44 = local_t2p_l157_50fb04dc1b_42
        value_45 = value_44
        value_46 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_41, value_45, True)
        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_46, True)
        value_48 = state.global____npm_cache_packages_e149b34141797f1bdf_39a64324ee
        value_48 = value_48._value if not value_48._state else value_48.get()
        value_49 = 0.0
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_49,))
        value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_48, value_50, True)
        value_52 = state.global____npm_cache_packages_e149b34141797f1bdf_c90c5a8e6d
        value_52 = value_52._value if not value_52._state else value_52.get()
        value_53 = 1.0
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_53,))
        value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_52, value_54, True)
        value_56 = state.global____npm_cache_packages_e149b34141797f1bdf_7c7ebd1d91
        value_56 = value_56._value if not value_56._state else value_56.get()
        value_57 = 2.0
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_57,))
        value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_56, value_58, True)
        value_60 = state.global____npm_cache_packages_e149b34141797f1bdf_6552f6bd2f
        value_60 = value_60._value if not value_60._state else value_60.get()
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_60, value_61, True)
        value_63 = state.global____npm_cache_packages_e149b34141797f1bdf_bc46d7bcad
        value_63 = value_63._value if not value_63._state else value_63.get()
        value_64 = _Vector([], 0)
        local_t2p_l158_d72a5b5a82_64 = _Cell(value_64)
        value_66 = local_t2p_l158_d72a5b5a82_64
        value_67 = value_66
        value_68 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_67, True)
        value_69 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_63, value_68, True)
        value_70 = state.global____npm_cache_packages_e149b34141797f1bdf_cba22acf36
        value_70 = value_70._value if not value_70._state else value_70.get()
        value_71 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l159_6525af1b89_71 = value_71
        value_73 = local_t2p_l159_6525af1b89_71
        def value_74():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_fdcfbeca75(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_74()
            return _Function(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_fdcfbeca75, invoke, clone, state._function_code(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_fdcfbeca75), (state, ))
        value_75 = value_74()
        value_76 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "alloc", 3.0, "alloc(_inst, payload, empty) {\n        const bucket = handoff;\n        if (!bucket)\n            return empty;\n        handoff = undefined;\n        const entry = { value: empty, issues: null };\n        bucket.set(payload.value, entry);\n        open.push(entry);\n        return empty;\n    }", False, True, value_75, True)
        value_77 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_73, "alloc", value_76, True)
        value_78 = local_t2p_l159_6525af1b89_71
        def value_79():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_dd267c808d1e.fn____npm_cache_packages_e149b34141797f1bdf_773dc35768(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_79()
            return _Function(unit_dd267c808d1e.fn____npm_cache_packages_e149b34141797f1bdf_773dc35768, invoke, clone, state._function_code(unit_dd267c808d1e.fn____npm_cache_packages_e149b34141797f1bdf_773dc35768), (state, ))
        value_80 = value_79()
        value_81 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "guard", 1.0, "guard(inst) {\n        var _a;\n        (_a = inst._zod).deferred ?? (_a.deferred = []);\n        inst._zod.deferred.push(() => {\n            const base = inst._zod.parse;\n            const wrapped = (payload, ctx) => {\n                // The value is a placeholder a back-edge is still waiting on, so the cycle closes through this transform. Its output can't exist in time to bind.\n                if (ctx.direction !== \"backward\" && isBackEdge(ctx, payload.value))\n                    throw new $ZodCyclicError();\n                return base(payload, ctx);\n            };\n            inst._zod.parse = wrapped;\n            if (inst._zod.run === base)\n                inst._zod.run = wrapped;\n        });\n    }", False, True, value_80, True)
        value_82 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_78, "guard", value_81, True)
        value_83 = local_t2p_l159_6525af1b89_71
        def value_84():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_7f73d511dcbf.fn____npm_cache_packages_e149b34141797f1bdf_f5b69f9e8a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_84()
            return _Function(unit_7f73d511dcbf.fn____npm_cache_packages_e149b34141797f1bdf_f5b69f9e8a, invoke, clone, state._function_code(unit_7f73d511dcbf.fn____npm_cache_packages_e149b34141797f1bdf_f5b69f9e8a), (state, ))
        value_85 = value_84()
        value_86 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "attach", 1.0, "attach(inst) {\n        var _a;\n        let isRecursiveInst;\n        let rechecked = false;\n        // a recursive schema is re-entered many times per parse and its bucket never changes\n        let lastCtx;\n        let lastBucket;\n        // Wraps `parse` in a deferred so it sees the container's final parse. Core's own deferred copies `parse` into `run` when there are no checks, and it ran first, so `run` is patched to match; with checks, `run` reads `parse` dynamically.\n        (_a = inst._zod).deferred ?? (_a.deferred = []);\n        inst._zod.deferred.push(() => {\n            const base = inst._zod.parse;\n            const wrapped = (payload, ctx) => {\n                if (isRecursiveInst === undefined) {\n                    const walked = isRecursive(inst, new Set(), false);\n                    if (walked === NONE) {\n                        // Nothing here can ever fire, so take it back out.\n                        inst._zod.parse = base;\n                        if (inst._zod.run === wrapped)\n                            inst._zod.run = base;\n                        return base(payload, ctx);\n                    }\n                    // this parse resolves the deferred edges on its own path, so ask once more before latching\n                    if (walked === PROVEN || rechecked)\n                        isRecursiveInst = true;\n                    else\n                        rechecked = true;\n                }\n                const input = payload.value;\n                if (!isRef(input))\n                    return base(payload, ctx);\n                let state = ctx[STATE];\n                if (!state) {\n                    state = { buckets: new WeakMap(), backEdges: undefined };\n                    ctx[STATE] = state;\n                }\n                let bucket;\n                if (lastCtx === ctx) {\n                    bucket = lastBucket;\n                }\n                else {\n                    bucket = bucketFor(state, inst);\n                    lastCtx = ctx;\n                    lastBucket = bucket;\n                }\n                const hit = bucket.get(input);\n                if (hit) {\n                    payload.value = hit.value;\n                    if (hit.issues) {\n                        if (hit.issues.length)\n                            payload.issues.push(...cloneIssues(hit.issues));\n                    }\n                    else {\n                        // Still being parsed: its own checks cover it, so skip them here.\n                        payload.memo = true;\n                        state.backEdges ?? (state.backEdges = new WeakSet());\n                        state.backEdges.add(hit.value);\n                    }\n                    return payload;\n                }\n                handoff = bucket;\n                const depth = open.length;\n                const result = base(payload, ctx);\n                handoff = undefined;\n                // A container that rejected its input outright allocated nothing.\n                const entry = open.length > depth ? open.pop() : undefined;\n                // Both paths written out so the sync one allocates no closure. It runs once per node, and capturing here cost more than everything else combined.\n                if (result instanceof Promise) {\n                    return result.then((r) => {\n                        if (entry)\n                            entry.issues = r.issues.length ? cloneIssues(r.issues) : NO_ISSUES;\n                        return r;\n                    });\n                }\n                if (entry)\n                    entry.issues = result.issues.length ? cloneIssues(result.issues) : NO_ISSUES;\n                return result;\n            };\n            inst._zod.parse = wrapped;\n            if (inst._zod.run === base)\n                inst._zod.run = wrapped;\n        });\n    }", False, True, value_85, True)
        value_87 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_83, "attach", value_86, True)
        value_88 = local_t2p_l159_6525af1b89_71
        value_89 = value_88
        value_90 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_70, value_89, True)
        return None
    except _Return as returned:
        return returned.value
