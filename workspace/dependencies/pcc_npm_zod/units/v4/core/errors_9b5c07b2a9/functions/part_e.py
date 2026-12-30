# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_073be4117d = False
def fn____npm_cache_packages_e149b34141797f1bdf_073be4117d(state, local_t2p_l82_620cd159b2_0, local_t2p_l83_8862fa430a_1, local_t2p_l84_b80febd6a6_2, local_t2p_l85_d19e62c43f_3, local_t2p_l86_e42fdd540d_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_073be4117d"
    if not _by_value:
        local_t2p_l85_d19e62c43f_3 = local_t2p_l85_d19e62c43f_3._value if not local_t2p_l85_d19e62c43f_3._state else local_t2p_l85_d19e62c43f_3.get()
        local_t2p_l86_e42fdd540d_4 = local_t2p_l86_e42fdd540d_4._value if not local_t2p_l86_e42fdd540d_4._state else local_t2p_l86_e42fdd540d_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_073be4117d, unit_232313f05355, unit_4bfbd134225b, unit_51fda80c043a, unit_54ffadb97ada, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_073be4117d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_9 as unit_4bfbd134225b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_8 as unit_54ffadb97ada
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_073be4117d = True
    try:
        value_6 = local_t2p_l86_e42fdd540d_4
        local_t2p_l87_b8501ed3b0_6 = value_6
        value_8 = local_t2p_l87_b8501ed3b0_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = _storage._equal_e18b50ad06c684(value_8, value_9)
        if value_10:
            def value_12():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_54ffadb97ada.fn____npm_cache_packages_e149b34141797f1bdf_7fa4d832b4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_12()
                return _Function(unit_54ffadb97ada.fn____npm_cache_packages_e149b34141797f1bdf_7fa4d832b4, invoke, clone, state._function_code(unit_54ffadb97ada.fn____npm_cache_packages_e149b34141797f1bdf_7fa4d832b4), (state, ))
            value_13 = value_12()
            value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(issue) => issue.message", False, True, value_13, True)
            value_11 = value_14
        else:
            value_15 = local_t2p_l87_b8501ed3b0_6
            value_11 = value_15
        value_16 = value_11
        local_t2p_l88_53a4f681e3_16 = value_16
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l89_8ab40717a2_18 = value_18
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "processError", False, True)
        local_t2p_l90_7eadb0def4_20 = value_20
        value_22 = local_t2p_l89_8ab40717a2_18
        value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l91_73f9084c56_23 = value_23
        value_25 = local_t2p_l91_73f9084c56_23
        value_26 = _Vector([], 0)
        local_t2p_l92_887e886a3b_26 = _Cell(value_26)
        value_28 = local_t2p_l92_887e886a3b_26
        value_29 = value_28
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_29, True)
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_25, "errors", value_30, True)
        value_32 = local_t2p_l91_73f9084c56_23
        value_33 = value_32
        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_33, True)
        value_35 = local_t2p_l90_7eadb0def4_20
        value_36 = local_t2p_l88_53a4f681e3_16
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l89_8ab40717a2_18
        value_39 = _Cell(value_38)
        value_40 = local_t2p_l90_7eadb0def4_20
        value_41 = _Cell(value_40)
        def value_42(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_4bfbd134225b.fn____npm_cache_packages_e149b34141797f1bdf_4397b2274e(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_43 = capture0._value if not capture0._state else capture0.get()
                value_44 = _storage._copy_e18b50ad06c684(value_43, True)
                value_45 = _Cell(value_44)
                value_46 = capture1._value if not capture1._state else capture1.get()
                value_47 = _Cell(value_46)
                value_48 = capture2._value if not capture2._state else capture2.get()
                value_49 = _Cell(value_48)
                return value_42(value_45, value_47, value_49)
            return _Function(unit_4bfbd134225b.fn____npm_cache_packages_e149b34141797f1bdf_4397b2274e, invoke, clone, state._function_code(unit_4bfbd134225b.fn____npm_cache_packages_e149b34141797f1bdf_4397b2274e), (state, capture0, capture1, capture2,))
        value_50 = value_42(value_37, value_39, value_41)
        value_51 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "processError", 1.0, "(error, path = []) => {\n        var _a;\n        for (const issue of error.issues) {\n            if (issue.code === \"invalid_union\" && issue.errors.length) {\n                // regular union error\n                issue.errors.map((issues) => processError({ issues }, [...path, ...issue.path]));\n            }\n            else if (issue.code === \"invalid_key\") {\n                processError({ issues: issue.issues }, [...path, ...issue.path]);\n            }\n            else if (issue.code === \"invalid_element\") {\n                processError({ issues: issue.issues }, [...path, ...issue.path]);\n            }\n            else {\n                const fullpath = [...path, ...issue.path];\n                if (fullpath.length === 0) {\n                    result.errors.push(mapper(issue));\n                    continue;\n                }\n                let curr = result;\n                let i = 0;\n                while (i < fullpath.length) {\n                    const el = fullpath[i];\n                    const terminal = i === fullpath.length - 1;\n                    if (typeof el === \"string\") {\n                        curr.properties ?? (curr.properties = {});\n                        // el may collide with an inherited property name (\"__proto__\",\n                        // \"constructor\", ...); ??= reads the prototype so the node is never\n                        // created and curr.errors.push throws. Guard with hasOwnProperty and\n                        // create the node with defineProperty so \"__proto__\" becomes a real\n                        // own key rather than invoking the prototype setter.\n                        if (!Object.prototype.hasOwnProperty.call(curr.properties, el)) {\n                            Object.defineProperty(curr.properties, el, {\n                                value: { errors: [] },\n                                enumerable: true,\n                                writable: true,\n                                configurable: true,\n                            });\n                        }\n                        curr = curr.properties[el];\n                    }\n                    else {\n                        curr.items ?? (curr.items = []);\n                        (_a = curr.items)[el] ?? (_a[el] = { errors: [] });\n                        curr = curr.items[el];\n                    }\n                    if (terminal) {\n                        curr.errors.push(mapper(issue));\n                    }\n                    i++;\n                }\n            }\n        }\n    }", False, True, value_50, True)
        value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_51, True)
        value_53 = local_t2p_l90_7eadb0def4_20
        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53, True)
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_56 = local_t2p_l85_d19e62c43f_3
        value_57 = _Cell(value_56)
        value_58 = _Vector([value_57], 1)
        local_t2p_l93_bae8f70828_58 = _Cell(value_58)
        value_60 = local_t2p_l93_bae8f70828_58
        value_61 = value_60
        value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_54, value_55, value_61, "processError", True, True)
        value_63 = local_t2p_l89_8ab40717a2_18
        value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63, True)
        return value_64
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_65
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_773052a906 = False
def fn____npm_cache_packages_e149b34141797f1bdf_773052a906(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_773052a906"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_773052a906, unit_4bfbd134225b, unit_54ffadb97ada, unit_5f1acd6a945c, unit_6748c8aed5c7, unit_bfbc2b50ba7f, unit_dee645e4c6e9
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_773052a906:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_9 as unit_4bfbd134225b
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_8 as unit_54ffadb97ada
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import errors_9b5c07b2a9 as unit_6748c8aed5c7
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_a as unit_bfbc2b50ba7f
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_3 as unit_dee645e4c6e9
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_773052a906 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_54ffadb97ada.fn____npm_cache_packages_e149b34141797f1bdf_575352279b(state)
            def clone():
                return value_2()
            return _Function(unit_54ffadb97ada.fn____npm_cache_packages_e149b34141797f1bdf_575352279b, invoke, clone, state._function_code(unit_54ffadb97ada.fn____npm_cache_packages_e149b34141797f1bdf_575352279b), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "$ZodError", value_1, "$ZodError_2440", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return unit_dee645e4c6e9.fn____npm_cache_packages_e149b34141797f1bdf_97dd42c3ca(state)
            def clone():
                return value_7()
            return _Function(unit_dee645e4c6e9.fn____npm_cache_packages_e149b34141797f1bdf_97dd42c3ca, invoke, clone, state._function_code(unit_dee645e4c6e9.fn____npm_cache_packages_e149b34141797f1bdf_97dd42c3ca), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "$ZodRealError", value_6, "$ZodRealError_2505", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_11 = value_11._value if not value_11._state else value_11.get()
        def value_12():
            def invoke():
                return unit_bfbc2b50ba7f.fn____npm_cache_packages_e149b34141797f1bdf_19acfc52c3(state)
            def clone():
                return value_12()
            return _Function(unit_bfbc2b50ba7f.fn____npm_cache_packages_e149b34141797f1bdf_19acfc52c3, invoke, clone, state._function_code(unit_bfbc2b50ba7f.fn____npm_cache_packages_e149b34141797f1bdf_19acfc52c3), (state, ))
        value_13 = value_12()
        value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "flattenError", value_11, "flattenError_3205", value_13, True)
        value_15 = _Cell(value_14)
        value_16 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_16 = value_16._value if not value_16._state else value_16.get()
        def value_17():
            def invoke():
                return unit_bfbc2b50ba7f.fn____npm_cache_packages_e149b34141797f1bdf_d4775daeec(state)
            def clone():
                return value_17()
            return _Function(unit_bfbc2b50ba7f.fn____npm_cache_packages_e149b34141797f1bdf_d4775daeec, invoke, clone, state._function_code(unit_bfbc2b50ba7f.fn____npm_cache_packages_e149b34141797f1bdf_d4775daeec), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "formatError", value_16, "formatError_3603", value_18, True)
        value_20 = _Cell(value_19)
        value_21 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_21 = value_21._value if not value_21._state else value_21.get()
        def value_22():
            def invoke():
                return unit_54ffadb97ada.fn____npm_cache_packages_e149b34141797f1bdf_a9a79b54a6(state)
            def clone():
                return value_22()
            return _Function(unit_54ffadb97ada.fn____npm_cache_packages_e149b34141797f1bdf_a9a79b54a6, invoke, clone, state._function_code(unit_54ffadb97ada.fn____npm_cache_packages_e149b34141797f1bdf_a9a79b54a6), (state, ))
        value_23 = value_22()
        value_24 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "treeifyError", value_21, "treeifyError_6505", value_23, True)
        value_25 = _Cell(value_24)
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_26 = value_26._value if not value_26._state else value_26.get()
        def value_27():
            def invoke():
                return unit_4bfbd134225b.fn____npm_cache_packages_e149b34141797f1bdf_05a98bb788(state)
            def clone():
                return value_27()
            return _Function(unit_4bfbd134225b.fn____npm_cache_packages_e149b34141797f1bdf_05a98bb788, invoke, clone, state._function_code(unit_4bfbd134225b.fn____npm_cache_packages_e149b34141797f1bdf_05a98bb788), (state, ))
        value_28 = value_27()
        value_29 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "toDotPath", value_26, "toDotPath_9851", value_28, True)
        value_30 = _Cell(value_29)
        value_31 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_31 = value_31._value if not value_31._state else value_31.get()
        def value_32():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_380e8016f5(state)
            def clone():
                return value_32()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_380e8016f5, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_380e8016f5), (state, ))
        value_33 = value_32()
        value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "prettifyError", value_31, "prettifyError_10426", value_33, True)
        value_35 = _Cell(value_34)
        value_36 = _Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35], 7)
        local_t2p_l187_a8ac76b31e_36 = _Cell(value_36)
        value_38 = local_t2p_l187_a8ac76b31e_36
        return value_38
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b98410d5fe = False
def fn____npm_cache_packages_e149b34141797f1bdf_b98410d5fe(state, local_t2p_l220_e44eb8cb0e_0, local_t2p_l221_d6c300ab65_1, local_t2p_l222_6f0d581dde_2, local_t2p_l223_5ab93ccfa9_3, local_t2p_l224_cf6aece5de_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b98410d5fe"
    if not _by_value:
        local_t2p_l223_5ab93ccfa9_3 = local_t2p_l223_5ab93ccfa9_3._value if not local_t2p_l223_5ab93ccfa9_3._state else local_t2p_l223_5ab93ccfa9_3.get()
        local_t2p_l224_cf6aece5de_4 = local_t2p_l224_cf6aece5de_4._value if not local_t2p_l224_cf6aece5de_4._state else local_t2p_l224_cf6aece5de_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b98410d5fe, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b98410d5fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b98410d5fe = True
    try:
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l225_a8efe57cb0_6 = value_6
        value_8 = local_t2p_l225_a8efe57cb0_6
        value_9 = "defineProperty"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l226_6c9e9c148d_11 = value_11
        value_13 = local_t2p_l225_a8efe57cb0_6
        value_14 = local_t2p_l226_6c9e9c148d_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l227_2d4d13c241_15 = value_15
        value_17 = local_t2p_l227_2d4d13c241_15
        value_18 = local_t2p_l225_a8efe57cb0_6
        value_19 = local_t2p_l226_6c9e9c148d_11
        value_20 = local_t2p_l223_5ab93ccfa9_3
        value_21 = _Cell(value_20)
        value_22 = "toString"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = _Cell(value_23)
        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l228_6a7fb1bc94_25 = value_25
        value_27 = local_t2p_l228_6a7fb1bc94_25
        value_28 = local_t2p_l224_cf6aece5de_4
        value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_27, "value", value_28, True)
        value_30 = local_t2p_l228_6a7fb1bc94_25
        value_31 = True
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_30, "configurable", value_32, True)
        value_34 = local_t2p_l228_6a7fb1bc94_25
        value_35 = True
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_34, "writable", value_36, True)
        value_38 = local_t2p_l228_6a7fb1bc94_25
        value_39 = value_38
        value_40 = _Cell(value_39)
        value_41 = _Vector([value_21, value_24, value_40], 3)
        local_t2p_l229_5aaa784563_41 = _Cell(value_41)
        value_43 = local_t2p_l229_5aaa784563_41
        value_44 = value_43
        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_44, True)
        value_46 = value_45
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_47
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e4f6a4c0c1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e4f6a4c0c1(state, local_t2p_l274_814c01004e_0, local_t2p_l275_13f950b6f8_1, local_t2p_l276_55f02fefb6_2, local_t2p_l277_0aa4415d08_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e4f6a4c0c1"
    if not _by_value:
        local_t2p_l274_814c01004e_0 = local_t2p_l274_814c01004e_0._value if not local_t2p_l274_814c01004e_0._state else local_t2p_l274_814c01004e_0.get()
        local_t2p_l275_13f950b6f8_1 = local_t2p_l275_13f950b6f8_1._value if not local_t2p_l275_13f950b6f8_1._state else local_t2p_l275_13f950b6f8_1.get()
        local_t2p_l277_0aa4415d08_3 = local_t2p_l277_0aa4415d08_3._value if not local_t2p_l277_0aa4415d08_3._state else local_t2p_l277_0aa4415d08_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4f6a4c0c1, unit_51fda80c043a, unit_53c53f76f3c5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4f6a4c0c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_c as unit_53c53f76f3c5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e4f6a4c0c1 = True
    try:
        value_5 = local_t2p_l277_0aa4415d08_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l274_814c01004e_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l275_13f950b6f8_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l277_0aa4415d08_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l277_0aa4415d08_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_53c53f76f3c5.fn____npm_cache_packages_e149b34141797f1bdf_fcd7712006(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a97d0d61ae = False
def fn____npm_cache_packages_e149b34141797f1bdf_a97d0d61ae(state, local_t2p_l389_3da7494dc8_0, local_t2p_l390_a7b6cdc305_1, local_t2p_l391_0a6d4143c5_2, local_t2p_l392_0156687b58_3, local_t2p_l393_684f42a4bb_4, local_t2p_l394_ee865972b1_5, local_t2p_l395_a63f6b0a08_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a97d0d61ae"
    if not _by_value:
        local_t2p_l389_3da7494dc8_0 = local_t2p_l389_3da7494dc8_0._value if not local_t2p_l389_3da7494dc8_0._state else local_t2p_l389_3da7494dc8_0.get()
        local_t2p_l390_a7b6cdc305_1 = local_t2p_l390_a7b6cdc305_1._value if not local_t2p_l390_a7b6cdc305_1._state else local_t2p_l390_a7b6cdc305_1.get()
        local_t2p_l391_0a6d4143c5_2 = local_t2p_l391_0a6d4143c5_2._value if not local_t2p_l391_0a6d4143c5_2._state else local_t2p_l391_0a6d4143c5_2.get()
        local_t2p_l392_0156687b58_3 = local_t2p_l392_0156687b58_3._value if not local_t2p_l392_0156687b58_3._state else local_t2p_l392_0156687b58_3.get()
        local_t2p_l393_684f42a4bb_4 = local_t2p_l393_684f42a4bb_4._value if not local_t2p_l393_684f42a4bb_4._state else local_t2p_l393_684f42a4bb_4.get()
        local_t2p_l395_a63f6b0a08_6 = local_t2p_l395_a63f6b0a08_6._value if not local_t2p_l395_a63f6b0a08_6._state else local_t2p_l395_a63f6b0a08_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a97d0d61ae, unit_51fda80c043a, unit_54ffadb97ada
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a97d0d61ae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_8 as unit_54ffadb97ada
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a97d0d61ae = True
    try:
        value_8 = local_t2p_l389_3da7494dc8_0
        value_9 = local_t2p_l390_a7b6cdc305_1
        value_10 = local_t2p_l391_0a6d4143c5_2
        value_11 = local_t2p_l395_a63f6b0a08_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l392_0156687b58_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l393_684f42a4bb_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l395_a63f6b0a08_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = local_t2p_l395_a63f6b0a08_6
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 1.0, True)
        value_21 = unit_54ffadb97ada.fn____npm_cache_packages_e149b34141797f1bdf_5a8b8400f0(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bb1fcfe739 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bb1fcfe739(state, local_t2p_l526_573d1a5220_0, local_t2p_l527_e0c5459c24_1, local_t2p_l528_c499f3437c_2, local_t2p_l529_e1ecbfe862_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bb1fcfe739"
    if not _by_value:
        local_t2p_l526_573d1a5220_0 = local_t2p_l526_573d1a5220_0._value if not local_t2p_l526_573d1a5220_0._state else local_t2p_l526_573d1a5220_0.get()
        local_t2p_l527_e0c5459c24_1 = local_t2p_l527_e0c5459c24_1._value if not local_t2p_l527_e0c5459c24_1._state else local_t2p_l527_e0c5459c24_1.get()
        local_t2p_l529_e1ecbfe862_3 = local_t2p_l529_e1ecbfe862_3._value if not local_t2p_l529_e1ecbfe862_3._state else local_t2p_l529_e1ecbfe862_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb1fcfe739, unit_51fda80c043a, unit_54ffadb97ada
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb1fcfe739:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_8 as unit_54ffadb97ada
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb1fcfe739 = True
    try:
        value_5 = local_t2p_l527_e0c5459c24_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l529_e1ecbfe862_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l526_573d1a5220_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l529_e1ecbfe862_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_54ffadb97ada.fn____npm_cache_packages_e149b34141797f1bdf_b1a11643ef(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_380e8016f5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_380e8016f5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_380e8016f5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_380e8016f5, unit_73e301235121, unit_dee645e4c6e9
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_380e8016f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_3 as unit_dee645e4c6e9
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_380e8016f5 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_dee645e4c6e9.fn____npm_cache_packages_e149b34141797f1bdf_359a0e88c6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_dee645e4c6e9.fn____npm_cache_packages_e149b34141797f1bdf_359a0e88c6, invoke, clone, state._function_code(unit_dee645e4c6e9.fn____npm_cache_packages_e149b34141797f1bdf_359a0e88c6), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_errors_js:10426", "prettifyError", 1.0, "function prettifyError(error) {\n    const lines = [];\n    // sort by path length\n    const issues = [...error.issues].sort((a, b) => (a.path ?? []).length - (b.path ?? []).length);\n    // Process each issue\n    for (const issue of issues) {\n        lines.push(`✖ ${issue.message}`);\n        if (issue.path?.length)\n            lines.push(`  → at ${toDotPath(issue.path)}`);\n    }\n    // Convert Map to formatted string\n    return lines.join(\"\\n\");\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
