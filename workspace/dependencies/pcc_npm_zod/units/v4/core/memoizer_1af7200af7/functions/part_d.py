# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_5497a6b5a9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5497a6b5a9(state, local_t2p_l186_9ff616a9ae_0, local_t2p_l187_a8ac76b31e_1, local_t2p_l188_42f5e9db0d_2, local_t2p_l189_8a5c294126_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5497a6b5a9"
    if not _by_value:
        local_t2p_l186_9ff616a9ae_0 = local_t2p_l186_9ff616a9ae_0._value if not local_t2p_l186_9ff616a9ae_0._state else local_t2p_l186_9ff616a9ae_0.get()
        local_t2p_l187_a8ac76b31e_1 = local_t2p_l187_a8ac76b31e_1._value if not local_t2p_l187_a8ac76b31e_1._state else local_t2p_l187_a8ac76b31e_1.get()
        local_t2p_l189_8a5c294126_3 = local_t2p_l189_8a5c294126_3._value if not local_t2p_l189_8a5c294126_3._state else local_t2p_l189_8a5c294126_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5497a6b5a9, unit_51fda80c043a, unit_7260c7fb02ef
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5497a6b5a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_6 as unit_7260c7fb02ef
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5497a6b5a9 = True
    try:
        value_5 = local_t2p_l189_8a5c294126_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l186_9ff616a9ae_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l187_a8ac76b31e_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l189_8a5c294126_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_7260c7fb02ef.fn____npm_cache_packages_e149b34141797f1bdf_607fa52725(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6af560f31a = False
def fn____npm_cache_packages_e149b34141797f1bdf_6af560f31a(state, local_t2p_l361_5f6d7b4964_0, local_t2p_l362_879b73cb89_1, local_t2p_l363_609a962c3d_2, local_t2p_l364_986e6144f4_3, local_t2p_l365_dc11485d25_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6af560f31a"
    if not _by_value:
        local_t2p_l361_5f6d7b4964_0 = local_t2p_l361_5f6d7b4964_0._value if not local_t2p_l361_5f6d7b4964_0._state else local_t2p_l361_5f6d7b4964_0.get()
        local_t2p_l362_879b73cb89_1 = local_t2p_l362_879b73cb89_1._value if not local_t2p_l362_879b73cb89_1._state else local_t2p_l362_879b73cb89_1.get()
        local_t2p_l363_609a962c3d_2 = local_t2p_l363_609a962c3d_2._value if not local_t2p_l363_609a962c3d_2._state else local_t2p_l363_609a962c3d_2.get()
        local_t2p_l365_dc11485d25_4 = local_t2p_l365_dc11485d25_4._value if not local_t2p_l365_dc11485d25_4._state else local_t2p_l365_dc11485d25_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6af560f31a, unit_0901f13d1704, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6af560f31a:
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_b as unit_0901f13d1704
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6af560f31a = True
    try:
        value_6 = local_t2p_l361_5f6d7b4964_0
        value_7 = local_t2p_l365_dc11485d25_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l362_879b73cb89_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l363_609a962c3d_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l365_dc11485d25_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_0901f13d1704.fn____npm_cache_packages_e149b34141797f1bdf_a20208ca16(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e4fb445c4e = False
def fn____npm_cache_packages_e149b34141797f1bdf_e4fb445c4e(state, local_t2p_l461_2459c399db_0, local_t2p_l462_8dbc4a143e_1, local_t2p_l463_04970c883d_2, local_t2p_l464_06b95a23fa_3, local_t2p_l465_674f3ec0aa_4, local_t2p_l466_b2a921a891_5, local_t2p_l467_77efe3b9a4_6, local_t2p_l468_2160f67ed6_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e4fb445c4e"
    if not _by_value:
        local_t2p_l461_2459c399db_0 = local_t2p_l461_2459c399db_0._value if not local_t2p_l461_2459c399db_0._state else local_t2p_l461_2459c399db_0.get()
        local_t2p_l462_8dbc4a143e_1 = local_t2p_l462_8dbc4a143e_1._value if not local_t2p_l462_8dbc4a143e_1._state else local_t2p_l462_8dbc4a143e_1.get()
        local_t2p_l463_04970c883d_2 = local_t2p_l463_04970c883d_2._value if not local_t2p_l463_04970c883d_2._state else local_t2p_l463_04970c883d_2.get()
        local_t2p_l464_06b95a23fa_3 = local_t2p_l464_06b95a23fa_3._value if not local_t2p_l464_06b95a23fa_3._state else local_t2p_l464_06b95a23fa_3.get()
        local_t2p_l465_674f3ec0aa_4 = local_t2p_l465_674f3ec0aa_4._value if not local_t2p_l465_674f3ec0aa_4._state else local_t2p_l465_674f3ec0aa_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4fb445c4e, unit_0d95b9352a6d, unit_4d89f1d7a209, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4fb445c4e:
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_2 as unit_0d95b9352a6d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4fb445c4e = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "base", False, True)
        local_t2p_l469_aa49a37ac2_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "wrapped", False, True)
        local_t2p_l470_0dc2b312c2_11 = value_11
        value_13 = local_t2p_l469_aa49a37ac2_9
        value_14 = local_t2p_l461_2459c399db_0
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "_zod", True)
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "parse", True)
        value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_16, True)
        value_18 = local_t2p_l470_0dc2b312c2_11
        value_19 = local_t2p_l461_2459c399db_0
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l462_8dbc4a143e_1
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l463_04970c883d_2
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l464_06b95a23fa_3
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l465_674f3ec0aa_4
        value_28 = _Cell(value_27)
        value_29 = local_t2p_l469_aa49a37ac2_9
        value_30 = _Cell(value_29)
        value_31 = local_t2p_l470_0dc2b312c2_11
        value_32 = _Cell(value_31)
        def value_33(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
            def invoke(argument7, argument8, argument9, argument10):
                return unit_0d95b9352a6d.fn____npm_cache_packages_e149b34141797f1bdf_e2d1d6d4c8(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7), _Cell(argument8), _Cell(argument9), _Cell(argument10))
            def clone():
                value_34 = capture0._value if not capture0._state else capture0.get()
                value_35 = _storage._copy_e18b50ad06c684(value_34, True)
                value_36 = _Cell(value_35)
                value_37 = capture1._value if not capture1._state else capture1.get()
                value_38 = _Cell(value_37)
                value_39 = capture2._value if not capture2._state else capture2.get()
                value_40 = _Cell(value_39)
                value_41 = capture3._value if not capture3._state else capture3.get()
                value_42 = _Cell(value_41)
                value_43 = capture4._value if not capture4._state else capture4.get()
                value_44 = _Cell(value_43)
                value_45 = capture5._value if not capture5._state else capture5.get()
                value_46 = _Cell(value_45)
                value_47 = capture6._value if not capture6._state else capture6.get()
                value_48 = _Cell(value_47)
                return value_33(value_36, value_38, value_40, value_42, value_44, value_46, value_48)
            return _Function(unit_0d95b9352a6d.fn____npm_cache_packages_e149b34141797f1bdf_e2d1d6d4c8, invoke, clone, state._function_code(unit_0d95b9352a6d.fn____npm_cache_packages_e149b34141797f1bdf_e2d1d6d4c8), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
        value_49 = value_33(value_20, value_22, value_24, value_26, value_28, value_30, value_32)
        value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "wrapped", 2.0, "(payload, ctx) => {\n                if (isRecursiveInst === undefined) {\n                    const walked = isRecursive(inst, new Set(), false);\n                    if (walked === NONE) {\n                        // Nothing here can ever fire, so take it back out.\n                        inst._zod.parse = base;\n                        if (inst._zod.run === wrapped)\n                            inst._zod.run = base;\n                        return base(payload, ctx);\n                    }\n                    // this parse resolves the deferred edges on its own path, so ask once more before latching\n                    if (walked === PROVEN || rechecked)\n                        isRecursiveInst = true;\n                    else\n                        rechecked = true;\n                }\n                const input = payload.value;\n                if (!isRef(input))\n                    return base(payload, ctx);\n                let state = ctx[STATE];\n                if (!state) {\n                    state = { buckets: new WeakMap(), backEdges: undefined };\n                    ctx[STATE] = state;\n                }\n                let bucket;\n                if (lastCtx === ctx) {\n                    bucket = lastBucket;\n                }\n                else {\n                    bucket = bucketFor(state, inst);\n                    lastCtx = ctx;\n                    lastBucket = bucket;\n                }\n                const hit = bucket.get(input);\n                if (hit) {\n                    payload.value = hit.value;\n                    if (hit.issues) {\n                        if (hit.issues.length)\n                            payload.issues.push(...cloneIssues(hit.issues));\n                    }\n                    else {\n                        // Still being parsed: its own checks cover it, so skip them here.\n                        payload.memo = true;\n                        state.backEdges ?? (state.backEdges = new WeakSet());\n                        state.backEdges.add(hit.value);\n                    }\n                    return payload;\n                }\n                handoff = bucket;\n                const depth = open.length;\n                const result = base(payload, ctx);\n                handoff = undefined;\n                // A container that rejected its input outright allocated nothing.\n                const entry = open.length > depth ? open.pop() : undefined;\n                // Both paths written out so the sync one allocates no closure. It runs once per node, and capturing here cost more than everything else combined.\n                if (result instanceof Promise) {\n                    return result.then((r) => {\n                        if (entry)\n                            entry.issues = r.issues.length ? cloneIssues(r.issues) : NO_ISSUES;\n                        return r;\n                    });\n                }\n                if (entry)\n                    entry.issues = result.issues.length ? cloneIssues(result.issues) : NO_ISSUES;\n                return result;\n            }", False, True, value_49, True)
        value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_50, True)
        value_52 = local_t2p_l461_2459c399db_0
        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "_zod", True)
        local_t2p_l471_c83676c4ec_53 = value_53
        value_55 = "parse"
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
        local_t2p_l472_0e053d156a_56 = value_56
        value_58 = local_t2p_l470_0dc2b312c2_11
        value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_58, True)
        local_t2p_l473_c953517ffb_59 = value_59
        value_61 = local_t2p_l471_c83676c4ec_53
        value_62 = local_t2p_l472_0e053d156a_56
        value_63 = local_t2p_l473_c953517ffb_59
        value_64 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_61, value_62, value_63, True, True)
        value_65 = local_t2p_l473_c953517ffb_59
        value_66 = value_65
        value_67 = value_66
        value_68 = local_t2p_l461_2459c399db_0
        value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_68, "_zod", True)
        value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_69, "run", True)
        value_71 = local_t2p_l469_aa49a37ac2_9
        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71, True)
        value_73 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_70, value_72, True)
        value_74 = value_73
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_74,))
        value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_75, True)
        if value_76:
            value_77 = local_t2p_l461_2459c399db_0
            value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_77, "_zod", True)
            local_t2p_l474_1c07885d0b_78 = value_78
            value_80 = "run"
            value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
            local_t2p_l475_7e914a0058_81 = value_81
            value_83 = local_t2p_l470_0dc2b312c2_11
            value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83, True)
            local_t2p_l476_ffeb3cef7b_84 = value_84
            value_86 = local_t2p_l474_1c07885d0b_78
            value_87 = local_t2p_l475_7e914a0058_81
            value_88 = local_t2p_l476_ffeb3cef7b_84
            value_89 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_86, value_87, value_88, True, True)
            value_90 = local_t2p_l476_ffeb3cef7b_84
            value_91 = value_90
            value_92 = value_91
        else:
            pass
        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_93
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a556abab9c = False
def fn____npm_cache_packages_e149b34141797f1bdf_a556abab9c(state, local_t2p_l514_a1b60fd3d9_0, local_t2p_l515_5a7553e71f_1, local_t2p_l516_ae30b01bc5_2, local_t2p_l517_0d317d136f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a556abab9c"
    if not _by_value:
        local_t2p_l514_a1b60fd3d9_0 = local_t2p_l514_a1b60fd3d9_0._value if not local_t2p_l514_a1b60fd3d9_0._state else local_t2p_l514_a1b60fd3d9_0.get()
        local_t2p_l515_5a7553e71f_1 = local_t2p_l515_5a7553e71f_1._value if not local_t2p_l515_5a7553e71f_1._state else local_t2p_l515_5a7553e71f_1.get()
        local_t2p_l517_0d317d136f_3 = local_t2p_l517_0d317d136f_3._value if not local_t2p_l517_0d317d136f_3._state else local_t2p_l517_0d317d136f_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a556abab9c, unit_7260c7fb02ef
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a556abab9c:
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_6 as unit_7260c7fb02ef
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a556abab9c = True
    try:
        value_5 = local_t2p_l515_5a7553e71f_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l517_0d317d136f_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l514_a1b60fd3d9_0
        value_10 = _Cell(value_9)
        value_11 = unit_7260c7fb02ef.fn____npm_cache_packages_e149b34141797f1bdf_b855d21ee8(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4d28969c86 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4d28969c86(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4d28969c86"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d28969c86, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d28969c86:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d28969c86 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "STATE", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
