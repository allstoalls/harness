# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_c98f66fa13 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c98f66fa13(state, local_t2p_l830_503ec3ddf1_0, local_t2p_l831_ccd751c3fb_1, local_t2p_l832_11000a4a39_2, local_t2p_l833_1647a4a6e9_3, local_t2p_l834_20f6b72b5c_4, local_t2p_l835_11a38ffe53_5, local_t2p_l836_70b0063153_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c98f66fa13"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c98f66fa13, unit_1cd8e40752bf, unit_232313f05355, unit_5f1acd6a945c, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c98f66fa13:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c98f66fa13 = True
    with state._heap.frame(state, (local_t2p_l830_503ec3ddf1_0, local_t2p_l831_ccd751c3fb_1, local_t2p_l832_11000a4a39_2, local_t2p_l833_1647a4a6e9_3, local_t2p_l834_20f6b72b5c_4, local_t2p_l835_11a38ffe53_5, local_t2p_l836_70b0063153_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_9, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    try:
                        value_16 = local_t2p_l833_1647a4a6e9_3.get()
                        value_17 = _Cell(value_16)
                        value_18 = local_t2p_l834_20f6b72b5c_4.get()
                        value_19 = _Cell(value_18)
                        value_20 = local_t2p_l835_11a38ffe53_5.get()
                        value_21 = _Cell(value_20)
                        value_22 = local_t2p_l836_70b0063153_6.get()
                        value_23 = _Cell(value_22)
                        value_24 = "BigInt cannot be represented in JSON Schema"
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                        value_26 = _Cell(value_25)
                        value_27 = _Vector([value_17, value_19, value_21, value_23, value_26], 5)
                        local_t2p_l837_b176fe1916_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l837_b176fe1916_27)
                    value_30 = value_29
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_13, value_15, value_31, value_32, value_33)
                _stmt_stack[-1].append(value_34)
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
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_35)
                return value_35
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_37011c14fa = False
def fn____npm_cache_packages_e149b34141797f1bdf_37011c14fa(state, local_t2p_l917_2f1829726b_0, local_t2p_l918_0317907e44_1, local_t2p_l919_656cf0cafa_2, local_t2p_l920_69fd72e8f7_3, local_t2p_l921_7b8cf40a5a_4, local_t2p_l922_ec6882db8b_5, local_t2p_l923_8eaca52f49_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_37011c14fa"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_37011c14fa, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_37011c14fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_37011c14fa = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_8
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l917_2f1829726b_0, local_t2p_l918_0317907e44_1, local_t2p_l919_656cf0cafa_2, local_t2p_l920_69fd72e8f7_3, local_t2p_l921_7b8cf40a5a_4, local_t2p_l922_ec6882db8b_5, local_t2p_l923_8eaca52f49_6, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c2265b29a3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c2265b29a3(state, local_t2p_l998_cf72a4614e_0, local_t2p_l999_3cd42adecc_1, local_t2p_l1000_690feb8b54_2, local_t2p_l1001_6a48753693_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c2265b29a3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c2265b29a3, unit_3608efc98909, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c2265b29a3:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_e as unit_3608efc98909
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c2265b29a3 = True
    with state._heap.frame(state, (local_t2p_l998_cf72a4614e_0, local_t2p_l999_3cd42adecc_1, local_t2p_l1000_690feb8b54_2, local_t2p_l1001_6a48753693_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1001_6a48753693_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l998_cf72a4614e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l999_3cd42adecc_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1001_6a48753693_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1001_6a48753693_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1001_6a48753693_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1001_6a48753693_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_513e0063b8(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8f9f5c9c34 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8f9f5c9c34(state, local_t2p_l1575_20a0f2bf0e_0, local_t2p_l1576_0335a5efcf_1, local_t2p_l1577_59efa7a20f_2, local_t2p_l1578_7ac6d9586f_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8f9f5c9c34"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f9f5c9c34, unit_c5fed1039dd5, unit_e3a01217c215
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f9f5c9c34:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_f as unit_e3a01217c215
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f9f5c9c34 = True
    with state._heap.frame(state, (local_t2p_l1575_20a0f2bf0e_0, local_t2p_l1576_0335a5efcf_1, local_t2p_l1577_59efa7a20f_2, local_t2p_l1578_7ac6d9586f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1576_0335a5efcf_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1578_7ac6d9586f_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1575_20a0f2bf0e_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1578_7ac6d9586f_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1578_7ac6d9586f_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1578_7ac6d9586f_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_8d9337f5fe(state, value_6, value_8, value_10, value_15, value_20, value_25)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6eeaf26341 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6eeaf26341(state, local_t2p_l1579_8206e46504_0, local_t2p_l1580_1909955480_1, local_t2p_l1581_2d87df055c_2, local_t2p_l1582_c8f5bd2fef_3, local_t2p_l1583_a645ce4491_4, local_t2p_l1584_dc044e874b_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6eeaf26341"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6eeaf26341, unit_232313f05355, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6eeaf26341:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6eeaf26341 = True
    with state._heap.frame(state, (local_t2p_l1579_8206e46504_0, local_t2p_l1580_1909955480_1, local_t2p_l1581_2d87df055c_2, local_t2p_l1582_c8f5bd2fef_3, local_t2p_l1583_a645ce4491_4, local_t2p_l1584_dc044e874b_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_json_schema_processors_js:21968")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("stringifyKeyNames")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(3.0)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("function stringifyKeyNames(bySchema, json, visited) {\n    // an extracted key that rewrites cannot go on sharing its definition — the string form a key position needs is not the number form every other reference wants — so it inlines. One that does not rewrite keeps the `$ref`.\n    if (json.$ref) {\n        // a recursive key holds its own reference inside its definition, so a node already on the path is left alone rather than resolved again\n        if (visited.has(json))\n            return json;\n        visited.add(json);\n        const def = bySchema.get(json)?.def;\n        if (!def)\n            return json;\n        const inlined = stringifyKeyNames(bySchema, def, visited);\n        return inlined === def ? json : inlined;\n    }\n    for (const keyword of [\"anyOf\", \"oneOf\"]) {\n        const branches = json[keyword];\n        if (!Array.isArray(branches))\n            continue;\n        const mapped = branches.map((branch) => stringifyKeyNames(bySchema, branch, visited));\n        // rebuilding regardless would detach a key that had nothing to re-express, dropping its `$ref` and leaking the internal `id`\n        if (mapped.some((branch, i) => branch !== branches[i]))\n            json = { ...json, [keyword]: mapped };\n    }\n    // a member that already admits a string leaves the key unconstrained, so the node's own type re-expresses only when every member is numeric\n    const types = Array.isArray(json.type) ? json.type : [json.type];\n    const numericType = !types.includes(\"string\") && types.some((t) => t === \"number\" || t === \"integer\");\n    // a heterogeneous key carries no type at all, so its numeric members are caught here instead\n    const values = json.enum ?? (json.const !== undefined ? [json.const] : undefined);\n    if (!numericType && !values?.some((v) => typeof v === \"number\"))\n        return json;\n    const { minimum, maximum, exclusiveMinimum, exclusiveMaximum, multipleOf, format, id, ...rest } = json;\n    if (rest.enum)\n        rest.enum = rest.enum.map((v) => (typeof v === \"number\" ? String(v) : v));\n    else if (typeof rest.const === \"number\")\n        rest.const = String(rest.const);\n    // a heterogeneous key keeps its absent type: the stringified members already say what a key may be\n    if (!numericType)\n        return rest;\n    rest.type = \"string\";\n    if (!values)\n        rest.pattern = (types.includes(\"number\") ? regexes.number : regexes.integer).source;\n    return rest;\n}")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                def value_13():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_8f9f5c9c34(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_13()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_8f9f5c9c34, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_8f9f5c9c34), (state, ))
                value_14 = _roots.keep(value_13())
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_7, value_8, value_9, value_10, value_11, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                with _roots.heap.scope_context:
                    try:
                        value_20 = local_t2p_l1579_8206e46504_0.get()
                        value_21 = _Cell(value_20)
                        value_22 = local_t2p_l1584_dc044e874b_5.get()
                        value_23 = _Cell(value_22)
                        value_24 = local_t2p_l1580_1909955480_1.get()
                        value_25 = _Cell(value_24)
                        value_26 = _Vector([value_21, value_23, value_25], 3)
                        local_t2p_l1585_321631bf4c_26 = _roots.bind(_Cell(value_26))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = _roots.keep(local_t2p_l1585_321631bf4c_26)
                    value_29 = value_28
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("stringifyKeyNames")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(True)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_17, value_19, value_30, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                _roots.operands[0].append(value_33)
                return value_33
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8aab908260 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8aab908260(state, local_t2p_l1629_225115dc4e_0, local_t2p_l1630_53c0918757_1, local_t2p_l1631_2c12d76c13_2, local_t2p_l1632_02766829db_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8aab908260"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8aab908260, unit_8372636341b8, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8aab908260:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_5 as unit_8372636341b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8aab908260 = True
    with state._heap.frame(state, (local_t2p_l1629_225115dc4e_0, local_t2p_l1630_53c0918757_1, local_t2p_l1631_2c12d76c13_2, local_t2p_l1632_02766829db_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1630_53c0918757_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1632_02766829db_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1629_225115dc4e_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1632_02766829db_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_6cc22ae92f(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ef343372c7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ef343372c7(state, local_t2p_l1648_8c5590b543_0, local_t2p_l1649_35b3f8847f_1, local_t2p_l1650_2056037574_2, local_t2p_l1651_c6cff4643a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ef343372c7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef343372c7, unit_8372636341b8, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef343372c7:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_5 as unit_8372636341b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef343372c7 = True
    with state._heap.frame(state, (local_t2p_l1648_8c5590b543_0, local_t2p_l1649_35b3f8847f_1, local_t2p_l1650_2056037574_2, local_t2p_l1651_c6cff4643a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1651_c6cff4643a_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1648_8c5590b543_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1649_35b3f8847f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1651_c6cff4643a_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_b6dd8c6796(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_768572c004 = False
def fn____npm_cache_packages_e149b34141797f1bdf_768572c004(state, local_t2p_l1784_efa9f9f464_0, local_t2p_l1785_f7aec42a27_1, local_t2p_l1786_18075c2c29_2, local_t2p_l1787_4c4167fdca_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_768572c004"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_768572c004, unit_2e1e15b8e991, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_768572c004:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_6 as unit_2e1e15b8e991
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_768572c004 = True
    with state._heap.frame(state, (local_t2p_l1784_efa9f9f464_0, local_t2p_l1785_f7aec42a27_1, local_t2p_l1786_18075c2c29_2, local_t2p_l1787_4c4167fdca_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1787_4c4167fdca_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1784_efa9f9f464_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1785_f7aec42a27_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1787_4c4167fdca_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1787_4c4167fdca_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1787_4c4167fdca_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1787_4c4167fdca_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_0c62b2b580(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4ead4306e2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4ead4306e2(state, local_t2p_l1788_4e6c2848ab_0, local_t2p_l1789_cf36b144ac_1, local_t2p_l1790_450274f35e_2, local_t2p_l1791_50f7ecbecc_3, local_t2p_l1792_aca0c38372_4, local_t2p_l1793_b2f3ee854f_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4ead4306e2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ead4306e2, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ead4306e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ead4306e2 = True
    with state._heap.frame(state, (local_t2p_l1788_4e6c2848ab_0, local_t2p_l1789_cf36b144ac_1, local_t2p_l1790_450274f35e_2, local_t2p_l1791_50f7ecbecc_3, local_t2p_l1792_aca0c38372_4, local_t2p_l1793_b2f3ee854f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1793_b2f3ee854f_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_8)
                value_10 = value_9
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = "bigint"
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_12, value_15)
                value_17 = not (value_16)
                value_18 = value_17
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_20)
                if value_21:
                    try:
                        value_22 = local_t2p_l1793_b2f3ee854f_5.get()
                        _roots.operands[0].append(value_22)
                        return value_22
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
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        try:
                            value_23 = True
                            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
                            local_t2p_l1794_f965f68674_24 = value_24
                            _roots.scopes[-1].append(local_t2p_l1794_f965f68674_24)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_26 = local_t2p_l1788_4e6c2848ab_0.get()
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l1794_f965f68674_24
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_27, value_29)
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
                        value_31 = local_t2p_l1794_f965f68674_24
                        value_32 = value_31
                    value_33 = _roots.keep(value_32)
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
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _roots.operands[0].append(value_34)
                return value_34
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_35)
                return value_35
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_76d9eebfe6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_76d9eebfe6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_76d9eebfe6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_76d9eebfe6, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_76d9eebfe6:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_76d9eebfe6 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_43a859fb72.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8428fc29e9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8428fc29e9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8428fc29e9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8428fc29e9, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8428fc29e9:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8428fc29e9 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_331f0c5819.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_19daa737be = False
def fn____npm_cache_packages_e149b34141797f1bdf_19daa737be(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_19daa737be"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_19daa737be, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_19daa737be:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_19daa737be = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9d08c8f596.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_93da360c4c = False
def fn____npm_cache_packages_e149b34141797f1bdf_93da360c4c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_93da360c4c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_93da360c4c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_93da360c4c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_93da360c4c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("nullProcessor")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ad4ff1777a = False
def fn____npm_cache_packages_e149b34141797f1bdf_ad4ff1777a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ad4ff1777a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad4ff1777a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad4ff1777a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad4ff1777a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("successProcessor")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_95a682c94a = False
def fn____npm_cache_packages_e149b34141797f1bdf_95a682c94a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_95a682c94a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_95a682c94a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_95a682c94a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_95a682c94a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("mapProcessor")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5b5e61f18a = False
def fn____npm_cache_packages_e149b34141797f1bdf_5b5e61f18a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5b5e61f18a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5b5e61f18a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5b5e61f18a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5b5e61f18a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("objectProcessor")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_acc8b804a5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_acc8b804a5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_acc8b804a5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_acc8b804a5, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_acc8b804a5:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_acc8b804a5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("unionProcessor")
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
