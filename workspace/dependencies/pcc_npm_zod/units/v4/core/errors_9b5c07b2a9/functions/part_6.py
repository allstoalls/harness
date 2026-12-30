# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_63b1b852fa = False
def fn____npm_cache_packages_e149b34141797f1bdf_63b1b852fa(state, local_t2p_l70_df915044d4_0, local_t2p_l71_410ee583b3_1, local_t2p_l72_8a8b358134_2, local_t2p_l73_0c46b7f83c_3, local_t2p_l74_dfd2936577_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_63b1b852fa"
    if not _by_value:
        local_t2p_l73_0c46b7f83c_3 = local_t2p_l73_0c46b7f83c_3._value if not local_t2p_l73_0c46b7f83c_3._state else local_t2p_l73_0c46b7f83c_3.get()
        local_t2p_l74_dfd2936577_4 = local_t2p_l74_dfd2936577_4._value if not local_t2p_l74_dfd2936577_4._state else local_t2p_l74_dfd2936577_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_63b1b852fa, unit_232313f05355, unit_3ba0cc875d5f, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563, unit_fd95ee7caf64
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_63b1b852fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_e as unit_3ba0cc875d5f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_0 as unit_fd95ee7caf64
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_63b1b852fa = True
    try:
        value_6 = local_t2p_l74_dfd2936577_4
        local_t2p_l75_8904cfc5f1_6 = value_6
        value_8 = local_t2p_l75_8904cfc5f1_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = _storage._equal_e18b50ad06c684(value_8, value_9)
        if value_10:
            def value_12():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_fd95ee7caf64.fn____npm_cache_packages_e149b34141797f1bdf_b944e8c7d5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_12()
                return _Function(unit_fd95ee7caf64.fn____npm_cache_packages_e149b34141797f1bdf_b944e8c7d5, invoke, clone, state._function_code(unit_fd95ee7caf64.fn____npm_cache_packages_e149b34141797f1bdf_b944e8c7d5), (state, ))
            value_13 = value_12()
            value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(issue) => issue.message", False, True, value_13, True)
            value_11 = value_14
        else:
            value_15 = local_t2p_l75_8904cfc5f1_6
            value_11 = value_15
        value_16 = value_11
        local_t2p_l76_7abea40ec6_16 = value_16
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fieldErrors", False, True)
        local_t2p_l77_93acd82ba8_18 = value_18
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "processError", False, True)
        local_t2p_l78_74f2c69a00_20 = value_20
        value_22 = local_t2p_l77_93acd82ba8_18
        value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l79_e582939d8a_23 = value_23
        value_25 = local_t2p_l79_e582939d8a_23
        value_26 = _Vector([], 0)
        local_t2p_l80_57d75c6e32_26 = _Cell(value_26)
        value_28 = local_t2p_l80_57d75c6e32_26
        value_29 = value_28
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_29, True)
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_25, "_errors", value_30, True)
        value_32 = local_t2p_l79_e582939d8a_23
        value_33 = value_32
        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_33, True)
        value_35 = local_t2p_l78_74f2c69a00_20
        value_36 = local_t2p_l76_7abea40ec6_16
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l77_93acd82ba8_18
        value_39 = _Cell(value_38)
        value_40 = local_t2p_l78_74f2c69a00_20
        value_41 = _Cell(value_40)
        def value_42(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_3ba0cc875d5f.fn____npm_cache_packages_e149b34141797f1bdf_a97d0d61ae(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_43 = capture0._value if not capture0._state else capture0.get()
                value_44 = _storage._copy_e18b50ad06c684(value_43, True)
                value_45 = _Cell(value_44)
                value_46 = capture1._value if not capture1._state else capture1.get()
                value_47 = _Cell(value_46)
                value_48 = capture2._value if not capture2._state else capture2.get()
                value_49 = _Cell(value_48)
                return value_42(value_45, value_47, value_49)
            return _Function(unit_3ba0cc875d5f.fn____npm_cache_packages_e149b34141797f1bdf_a97d0d61ae, invoke, clone, state._function_code(unit_3ba0cc875d5f.fn____npm_cache_packages_e149b34141797f1bdf_a97d0d61ae), (state, capture0, capture1, capture2,))
        value_50 = value_42(value_37, value_39, value_41)
        value_51 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "processError", 1.0, "(error, path = []) => {\n        for (const issue of error.issues) {\n            if (issue.code === \"invalid_union\" && issue.errors.length) {\n                issue.errors.map((issues) => processError({ issues }, [...path, ...issue.path]));\n            }\n            else if (issue.code === \"invalid_key\") {\n                processError({ issues: issue.issues }, [...path, ...issue.path]);\n            }\n            else if (issue.code === \"invalid_element\") {\n                processError({ issues: issue.issues }, [...path, ...issue.path]);\n            }\n            else {\n                const fullpath = [...path, ...issue.path];\n                if (fullpath.length === 0) {\n                    fieldErrors._errors.push(mapper(issue));\n                }\n                else {\n                    let curr = fieldErrors;\n                    let i = 0;\n                    while (i < fullpath.length) {\n                        const el = fullpath[i];\n                        const terminal = i === fullpath.length - 1;\n                        // `_errors` is reserved by this legacy format, so merge a matching path segment into the current node instead of treating its array as a child.\n                        if (el === \"_errors\") {\n                            if (terminal)\n                                curr._errors.push(mapper(issue));\n                            i++;\n                            continue;\n                        }\n                        // A path element may collide with an inherited property name such as\n                        // \"__proto__\" or \"constructor\". Truthiness checks read the prototype\n                        // (so no node is created, then ._errors.push throws), and bracket\n                        // assignment of \"__proto__\" hits the setter instead of creating an\n                        // own key. Guard the read with hasOwnProperty and create the node\n                        // with defineProperty so any path element becomes a real own key.\n                        if (!Object.prototype.hasOwnProperty.call(curr, el)) {\n                            Object.defineProperty(curr, el, {\n                                value: { _errors: [] },\n                                enumerable: true,\n                                writable: true,\n                                configurable: true,\n                            });\n                        }\n                        const node = curr[el];\n                        if (terminal) {\n                            node._errors.push(mapper(issue));\n                        }\n                        curr = node;\n                        i++;\n                    }\n                }\n            }\n        }\n    }", False, True, value_50, True)
        value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_51, True)
        value_53 = local_t2p_l78_74f2c69a00_20
        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53, True)
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_56 = local_t2p_l73_0c46b7f83c_3
        value_57 = _Cell(value_56)
        value_58 = _Vector([value_57], 1)
        local_t2p_l81_ac80d6242e_58 = _Cell(value_58)
        value_60 = local_t2p_l81_ac80d6242e_58
        value_61 = value_60
        value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_54, value_55, value_61, "processError", True, True)
        value_63 = local_t2p_l77_93acd82ba8_18
        value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63, True)
        return value_64
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_65
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_72ee9abe24 = False
def fn____npm_cache_packages_e149b34141797f1bdf_72ee9abe24(state, local_t2p_l286_8dc26dbca8_0, local_t2p_l287_01dde00aec_1, local_t2p_l288_8122bdc4d3_2, local_t2p_l289_4cb4af9464_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_72ee9abe24"
    if not _by_value:
        local_t2p_l286_8dc26dbca8_0 = local_t2p_l286_8dc26dbca8_0._value if not local_t2p_l286_8dc26dbca8_0._state else local_t2p_l286_8dc26dbca8_0.get()
        local_t2p_l287_01dde00aec_1 = local_t2p_l287_01dde00aec_1._value if not local_t2p_l287_01dde00aec_1._state else local_t2p_l287_01dde00aec_1.get()
        local_t2p_l289_4cb4af9464_3 = local_t2p_l289_4cb4af9464_3._value if not local_t2p_l289_4cb4af9464_3._state else local_t2p_l289_4cb4af9464_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_72ee9abe24, unit_51fda80c043a, unit_92bca863bc9e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_72ee9abe24:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_1 as unit_92bca863bc9e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_72ee9abe24 = True
    try:
        value_5 = local_t2p_l287_01dde00aec_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l289_4cb4af9464_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l286_8dc26dbca8_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l289_4cb4af9464_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l289_4cb4af9464_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l289_4cb4af9464_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_92bca863bc9e.fn____npm_cache_packages_e149b34141797f1bdf_2697da77a7(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_43cd7554da = False
def fn____npm_cache_packages_e149b34141797f1bdf_43cd7554da(state, local_t2p_l316_152145f1e3_0, local_t2p_l317_421895d534_1, local_t2p_l318_9016ab678c_2, local_t2p_l319_55f9447d0a_3, local_t2p_l320_011cf9de93_4, local_t2p_l321_fbd27d887b_5, local_t2p_l322_de35ee4485_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_43cd7554da"
    if not _by_value:
        local_t2p_l316_152145f1e3_0 = local_t2p_l316_152145f1e3_0._value if not local_t2p_l316_152145f1e3_0._state else local_t2p_l316_152145f1e3_0.get()
        local_t2p_l317_421895d534_1 = local_t2p_l317_421895d534_1._value if not local_t2p_l317_421895d534_1._state else local_t2p_l317_421895d534_1.get()
        local_t2p_l318_9016ab678c_2 = local_t2p_l318_9016ab678c_2._value if not local_t2p_l318_9016ab678c_2._state else local_t2p_l318_9016ab678c_2.get()
        local_t2p_l319_55f9447d0a_3 = local_t2p_l319_55f9447d0a_3._value if not local_t2p_l319_55f9447d0a_3._state else local_t2p_l319_55f9447d0a_3.get()
        local_t2p_l320_011cf9de93_4 = local_t2p_l320_011cf9de93_4._value if not local_t2p_l320_011cf9de93_4._state else local_t2p_l320_011cf9de93_4.get()
        local_t2p_l322_de35ee4485_6 = local_t2p_l322_de35ee4485_6._value if not local_t2p_l322_de35ee4485_6._state else local_t2p_l322_de35ee4485_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_43cd7554da, unit_4bfbd134225b, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_43cd7554da:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_9 as unit_4bfbd134225b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_43cd7554da = True
    try:
        value_8 = local_t2p_l316_152145f1e3_0
        value_9 = local_t2p_l317_421895d534_1
        value_10 = local_t2p_l318_9016ab678c_2
        value_11 = local_t2p_l322_de35ee4485_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l319_55f9447d0a_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l320_011cf9de93_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l322_de35ee4485_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = unit_4bfbd134225b.fn____npm_cache_packages_e149b34141797f1bdf_596055cfa1(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value
