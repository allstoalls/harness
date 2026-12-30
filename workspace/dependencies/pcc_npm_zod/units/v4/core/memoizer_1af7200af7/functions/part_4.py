# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_57477b7ca9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_57477b7ca9(state, local_t2p_l303_3e82642130_0, local_t2p_l304_f7bf752b09_1, local_t2p_l305_b60955803d_2, local_t2p_l306_e215249c92_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_57477b7ca9"
    if not _by_value:
        local_t2p_l303_3e82642130_0 = local_t2p_l303_3e82642130_0._value if not local_t2p_l303_3e82642130_0._state else local_t2p_l303_3e82642130_0.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_57477b7ca9, unit_0d95b9352a6d, unit_4d89f1d7a209, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_57477b7ca9:
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_2 as unit_0d95b9352a6d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_57477b7ca9 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "base", False, True)
        local_t2p_l307_165bfd6498_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "wrapped", False, True)
        local_t2p_l308_3e54626ab3_7 = value_7
        value_9 = local_t2p_l307_165bfd6498_5
        value_10 = local_t2p_l303_3e82642130_0
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "_zod", True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "parse", True)
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_12, True)
        value_14 = local_t2p_l308_3e54626ab3_7
        value_15 = local_t2p_l307_165bfd6498_5
        value_16 = _Cell(value_15)
        def value_17(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_0d95b9352a6d.fn____npm_cache_packages_e149b34141797f1bdf_5b5b735e89(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _Cell(value_18)
                return value_17(value_19)
            return _Function(unit_0d95b9352a6d.fn____npm_cache_packages_e149b34141797f1bdf_5b5b735e89, invoke, clone, state._function_code(unit_0d95b9352a6d.fn____npm_cache_packages_e149b34141797f1bdf_5b5b735e89), (state, capture0,))
        value_20 = value_17(value_16)
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "wrapped", 2.0, "(payload, ctx) => {\n                // The value is a placeholder a back-edge is still waiting on, so the cycle closes through this transform. Its output can't exist in time to bind.\n                if (ctx.direction !== \"backward\" && isBackEdge(ctx, payload.value))\n                    throw new $ZodCyclicError();\n                return base(payload, ctx);\n            }", False, True, value_20, True)
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_21, True)
        value_23 = local_t2p_l303_3e82642130_0
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "_zod", True)
        local_t2p_l309_1a90556cb8_24 = value_24
        value_26 = "parse"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        local_t2p_l310_3975a271aa_27 = value_27
        value_29 = local_t2p_l308_3e54626ab3_7
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29, True)
        local_t2p_l311_53ad2dc0e0_30 = value_30
        value_32 = local_t2p_l309_1a90556cb8_24
        value_33 = local_t2p_l310_3975a271aa_27
        value_34 = local_t2p_l311_53ad2dc0e0_30
        value_35 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_32, value_33, value_34, True, True)
        value_36 = local_t2p_l311_53ad2dc0e0_30
        value_37 = value_36
        value_38 = value_37
        value_39 = local_t2p_l303_3e82642130_0
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "_zod", True)
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_40, "run", True)
        value_42 = local_t2p_l307_165bfd6498_5
        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42, True)
        value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_41, value_43, True)
        value_45 = value_44
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_46, True)
        if value_47:
            value_48 = local_t2p_l303_3e82642130_0
            value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_48, "_zod", True)
            local_t2p_l312_ab6f8b126c_49 = value_49
            value_51 = "run"
            value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
            local_t2p_l313_f74b5ddcdd_52 = value_52
            value_54 = local_t2p_l308_3e54626ab3_7
            value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
            local_t2p_l314_1c638b37ab_55 = value_55
            value_57 = local_t2p_l312_ab6f8b126c_49
            value_58 = local_t2p_l313_f74b5ddcdd_52
            value_59 = local_t2p_l314_1c638b37ab_55
            value_60 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_57, value_58, value_59, True, True)
            value_61 = local_t2p_l314_1c638b37ab_55
            value_62 = value_61
            value_63 = value_62
        else:
            pass
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_64
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_be5d8c703e = False
def fn____npm_cache_packages_e149b34141797f1bdf_be5d8c703e(state, local_t2p_l486_cac44bebe9_0, local_t2p_l487_b0a398fc1c_1, local_t2p_l488_78b76163f2_2, local_t2p_l489_42336b02b8_3, local_t2p_l490_58e23165ad_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_be5d8c703e"
    if not _by_value:
        local_t2p_l490_58e23165ad_4 = local_t2p_l490_58e23165ad_4._value if not local_t2p_l490_58e23165ad_4._state else local_t2p_l490_58e23165ad_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_be5d8c703e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9be7310ff9d5, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_be5d8c703e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_c as unit_9be7310ff9d5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_be5d8c703e = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_a", True, True)
        local_t2p_l491_126243e8fb_6 = value_6
        value_8 = local_t2p_l491_126243e8fb_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_9, True)
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "isRecursiveInst", True, True)
        local_t2p_l492_e3178678e3_11 = value_11
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "rechecked", True, True)
        local_t2p_l493_fa8f39ed4f_13 = value_13
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "lastCtx", True, True)
        local_t2p_l494_ab787e6efb_15 = value_15
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "lastBucket", True, True)
        local_t2p_l495_67f356c5ec_17 = value_17
        value_19 = local_t2p_l492_e3178678e3_11
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_20, True)
        value_22 = local_t2p_l493_fa8f39ed4f_13
        value_23 = False
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_24, True)
        value_26 = local_t2p_l494_ab787e6efb_15
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_27, True)
        value_29 = local_t2p_l495_67f356c5ec_17
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_30, True)
        value_32 = local_t2p_l490_58e23165ad_4
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "_zod", True)
        local_t2p_l496_5b2a6fdfe1_33 = value_33
        value_35 = local_t2p_l491_126243e8fb_6
        value_36 = local_t2p_l496_5b2a6fdfe1_33
        value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_35, value_36, True)
        value_38 = local_t2p_l496_5b2a6fdfe1_33
        value_39 = value_38
        value_40 = value_39
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_40, "deferred", True)
        local_t2p_l497_ae6655a79d_41 = value_41
        value_43 = local_t2p_l497_ae6655a79d_41
        value_44 = value_43.tag
        value_45 = value_44 == 0
        value_46 = value_45
        if not value_45:
            value_47 = local_t2p_l497_ae6655a79d_41
            value_48 = value_47.tag
            value_49 = value_48 == 1
            value_46 = value_49
        if value_46:
            value_51 = local_t2p_l491_126243e8fb_6
            value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51, True)
            local_t2p_l498_469f77a78e_52 = value_52
            value_54 = "deferred"
            value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
            local_t2p_l499_e1383f4d52_55 = value_55
            value_57 = _Vector([], 0)
            local_t2p_l500_93817ce5d7_57 = _Cell(value_57)
            value_59 = local_t2p_l500_93817ce5d7_57
            value_60 = value_59
            value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_60, True)
            local_t2p_l501_1fb8749e80_61 = value_61
            value_63 = local_t2p_l498_469f77a78e_52
            value_64 = local_t2p_l499_e1383f4d52_55
            value_65 = local_t2p_l501_1fb8749e80_61
            value_66 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_63, value_64, value_65, True, True)
            value_67 = local_t2p_l501_1fb8749e80_61
            value_68 = value_67
            value_69 = value_68
            value_50 = value_69
        else:
            value_70 = local_t2p_l497_ae6655a79d_41
            value_50 = value_70
        value_71 = value_50
        value_72 = local_t2p_l490_58e23165ad_4
        value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_72, "_zod", True)
        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_73, "deferred", True)
        local_t2p_l502_99e128b1e4_74 = value_74
        value_76 = local_t2p_l502_99e128b1e4_74
        value_77 = "push"
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
        value_79 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_76, value_78, True)
        local_t2p_l503_ed16e6bea3_79 = value_79
        value_81 = local_t2p_l502_99e128b1e4_74
        value_82 = local_t2p_l503_ed16e6bea3_79
        value_83 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_81, value_82, True)
        local_t2p_l504_6040cb87d3_83 = value_83
        value_85 = local_t2p_l504_6040cb87d3_83
        value_86 = local_t2p_l502_99e128b1e4_74
        value_87 = local_t2p_l503_ed16e6bea3_79
        value_88 = local_t2p_l490_58e23165ad_4
        value_89 = _Cell(value_88)
        value_90 = local_t2p_l492_e3178678e3_11
        value_91 = _Cell(value_90)
        value_92 = local_t2p_l493_fa8f39ed4f_13
        value_93 = _Cell(value_92)
        value_94 = local_t2p_l494_ab787e6efb_15
        value_95 = _Cell(value_94)
        value_96 = local_t2p_l495_67f356c5ec_17
        value_97 = _Cell(value_96)
        def value_98(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5, argument6, argument7, argument8):
                return unit_9be7310ff9d5.fn____npm_cache_packages_e149b34141797f1bdf_8163ff0484(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
            def clone():
                value_99 = capture0._value if not capture0._state else capture0.get()
                value_100 = _storage._copy_e18b50ad06c684(value_99, True)
                value_101 = _Cell(value_100)
                value_102 = capture1._value if not capture1._state else capture1.get()
                value_103 = _Cell(value_102)
                value_104 = capture2._value if not capture2._state else capture2.get()
                value_105 = _Cell(value_104)
                value_106 = capture3._value if not capture3._state else capture3.get()
                value_107 = _Cell(value_106)
                value_108 = capture4._value if not capture4._state else capture4.get()
                value_109 = _Cell(value_108)
                return value_98(value_101, value_103, value_105, value_107, value_109)
            return _Function(unit_9be7310ff9d5.fn____npm_cache_packages_e149b34141797f1bdf_8163ff0484, invoke, clone, state._function_code(unit_9be7310ff9d5.fn____npm_cache_packages_e149b34141797f1bdf_8163ff0484), (state, capture0, capture1, capture2, capture3, capture4,))
        value_110 = value_98(value_89, value_91, value_93, value_95, value_97)
        value_111 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "() => {\n            const base = inst._zod.parse;\n            const wrapped = (payload, ctx) => {\n                if (isRecursiveInst === undefined) {\n                    const walked = isRecursive(inst, new Set(), false);\n                    if (walked === NONE) {\n                        // Nothing here can ever fire, so take it back out.\n                        inst._zod.parse = base;\n                        if (inst._zod.run === wrapped)\n                            inst._zod.run = base;\n                        return base(payload, ctx);\n                    }\n                    // this parse resolves the deferred edges on its own path, so ask once more before latching\n                    if (walked === PROVEN || rechecked)\n                        isRecursiveInst = true;\n                    else\n                        rechecked = true;\n                }\n                const input = payload.value;\n                if (!isRef(input))\n                    return base(payload, ctx);\n                let state = ctx[STATE];\n                if (!state) {\n                    state = { buckets: new WeakMap(), backEdges: undefined };\n                    ctx[STATE] = state;\n                }\n                let bucket;\n                if (lastCtx === ctx) {\n                    bucket = lastBucket;\n                }\n                else {\n                    bucket = bucketFor(state, inst);\n                    lastCtx = ctx;\n                    lastBucket = bucket;\n                }\n                const hit = bucket.get(input);\n                if (hit) {\n                    payload.value = hit.value;\n                    if (hit.issues) {\n                        if (hit.issues.length)\n                            payload.issues.push(...cloneIssues(hit.issues));\n                    }\n                    else {\n                        // Still being parsed: its own checks cover it, so skip them here.\n                        payload.memo = true;\n                        state.backEdges ?? (state.backEdges = new WeakSet());\n                        state.backEdges.add(hit.value);\n                    }\n                    return payload;\n                }\n                handoff = bucket;\n                const depth = open.length;\n                const result = base(payload, ctx);\n                handoff = undefined;\n                // A container that rejected its input outright allocated nothing.\n                const entry = open.length > depth ? open.pop() : undefined;\n                // Both paths written out so the sync one allocates no closure. It runs once per node, and capturing here cost more than everything else combined.\n                if (result instanceof Promise) {\n                    return result.then((r) => {\n                        if (entry)\n                            entry.issues = r.issues.length ? cloneIssues(r.issues) : NO_ISSUES;\n                        return r;\n                    });\n                }\n                if (entry)\n                    entry.issues = result.issues.length ? cloneIssues(result.issues) : NO_ISSUES;\n                return result;\n            };\n            inst._zod.parse = wrapped;\n            if (inst._zod.run === base)\n                inst._zod.run = wrapped;\n        }", False, True, value_110, True)
        value_112 = _Cell(value_111)
        value_113 = _Vector([value_112], 1)
        local_t2p_l505_c54c4e8bce_113 = _Cell(value_113)
        value_115 = local_t2p_l505_c54c4e8bce_113
        value_116 = value_115
        value_117 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_85, value_86, value_87, value_116, True)
        value_118 = value_117
        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_119
        return None
    except _Return as returned:
        return returned.value
