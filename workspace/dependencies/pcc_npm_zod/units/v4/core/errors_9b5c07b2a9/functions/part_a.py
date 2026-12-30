# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_14915d88e4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_14915d88e4(state, local_t2p_l509_30ff9f5cf5_0, local_t2p_l510_f728cb540b_1, local_t2p_l511_fda375da5f_2, local_t2p_l512_06d1e42187_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_14915d88e4"
    if not _by_value:
        local_t2p_l509_30ff9f5cf5_0 = local_t2p_l509_30ff9f5cf5_0._value if not local_t2p_l509_30ff9f5cf5_0._state else local_t2p_l509_30ff9f5cf5_0.get()
        local_t2p_l510_f728cb540b_1 = local_t2p_l510_f728cb540b_1._value if not local_t2p_l510_f728cb540b_1._state else local_t2p_l510_f728cb540b_1.get()
        local_t2p_l512_06d1e42187_3 = local_t2p_l512_06d1e42187_3._value if not local_t2p_l512_06d1e42187_3._state else local_t2p_l512_06d1e42187_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_14915d88e4, unit_51fda80c043a, unit_54ffadb97ada
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_14915d88e4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_8 as unit_54ffadb97ada
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_14915d88e4 = True
    try:
        value_5 = local_t2p_l512_06d1e42187_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l509_30ff9f5cf5_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l510_f728cb540b_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l512_06d1e42187_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_54ffadb97ada.fn____npm_cache_packages_e149b34141797f1bdf_f19a436e69(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_edc46262a5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_edc46262a5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_edc46262a5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_edc46262a5, unit_6748c8aed5c7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_edc46262a5:
        from pcc_npm_zod.units.v4.core import errors_9b5c07b2a9 as unit_6748c8aed5c7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_edc46262a5 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_19acfc52c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_19acfc52c3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_19acfc52c3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_19acfc52c3, unit_73e301235121, unit_92bca863bc9e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_19acfc52c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_1 as unit_92bca863bc9e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_19acfc52c3 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_92bca863bc9e.fn____npm_cache_packages_e149b34141797f1bdf_6d9ce00504(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_92bca863bc9e.fn____npm_cache_packages_e149b34141797f1bdf_6d9ce00504, invoke, clone, state._function_code(unit_92bca863bc9e.fn____npm_cache_packages_e149b34141797f1bdf_6d9ce00504), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_errors_js:3205", "flattenError", 1.0, "function flattenError(error, mapper = (issue) => issue.message) {\n    const fieldErrors = {};\n    const formErrors = [];\n    for (const sub of error.issues) {\n        if (sub.path.length > 0) {\n            node(fieldErrors, sub.path[0], () => []).push(mapper(sub));\n        }\n        else {\n            formErrors.push(mapper(sub));\n        }\n    }\n    return { formErrors, fieldErrors };\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d4775daeec = False
def fn____npm_cache_packages_e149b34141797f1bdf_d4775daeec(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d4775daeec"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d4775daeec, unit_54ffadb97ada, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d4775daeec:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_8 as unit_54ffadb97ada
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d4775daeec = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_54ffadb97ada.fn____npm_cache_packages_e149b34141797f1bdf_35d8ca1335(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_54ffadb97ada.fn____npm_cache_packages_e149b34141797f1bdf_35d8ca1335, invoke, clone, state._function_code(unit_54ffadb97ada.fn____npm_cache_packages_e149b34141797f1bdf_35d8ca1335), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_errors_js:3603", "formatError", 1.0, "function formatError(error, mapper = (issue) => issue.message) {\n    const fieldErrors = { _errors: [] };\n    const processError = (error, path = []) => {\n        for (const issue of error.issues) {\n            if (issue.code === \"invalid_union\" && issue.errors.length) {\n                issue.errors.map((issues) => processError({ issues }, [...path, ...issue.path]));\n            }\n            else if (issue.code === \"invalid_key\") {\n                processError({ issues: issue.issues }, [...path, ...issue.path]);\n            }\n            else if (issue.code === \"invalid_element\") {\n                processError({ issues: issue.issues }, [...path, ...issue.path]);\n            }\n            else {\n                const fullpath = [...path, ...issue.path];\n                if (fullpath.length === 0) {\n                    fieldErrors._errors.push(mapper(issue));\n                }\n                else {\n                    let curr = fieldErrors;\n                    let i = 0;\n                    while (i < fullpath.length) {\n                        const el = fullpath[i];\n                        const terminal = i === fullpath.length - 1;\n                        // `_errors` is reserved by this legacy format, so merge a matching path segment into the current node instead of treating its array as a child.\n                        if (el === \"_errors\") {\n                            if (terminal)\n                                curr._errors.push(mapper(issue));\n                            i++;\n                            continue;\n                        }\n                        // A path element may collide with an inherited property name such as\n                        // \"__proto__\" or \"constructor\". Truthiness checks read the prototype\n                        // (so no node is created, then ._errors.push throws), and bracket\n                        // assignment of \"__proto__\" hits the setter instead of creating an\n                        // own key. Guard the read with hasOwnProperty and create the node\n                        // with defineProperty so any path element becomes a real own key.\n                        if (!Object.prototype.hasOwnProperty.call(curr, el)) {\n                            Object.defineProperty(curr, el, {\n                                value: { _errors: [] },\n                                enumerable: true,\n                                writable: true,\n                                configurable: true,\n                            });\n                        }\n                        const node = curr[el];\n                        if (terminal) {\n                            node._errors.push(mapper(issue));\n                        }\n                        curr = node;\n                        i++;\n                    }\n                }\n            }\n        }\n    };\n    processError(error);\n    return fieldErrors;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
