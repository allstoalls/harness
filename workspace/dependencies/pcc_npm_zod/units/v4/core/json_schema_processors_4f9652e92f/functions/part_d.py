# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_c98f66fa13 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c98f66fa13(state, local_t2p_l830_503ec3ddf1_0, local_t2p_l831_ccd751c3fb_1, local_t2p_l832_11000a4a39_2, local_t2p_l833_1647a4a6e9_3, local_t2p_l834_20f6b72b5c_4, local_t2p_l835_11a38ffe53_5, local_t2p_l836_70b0063153_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c98f66fa13"
    if not _by_value:
        local_t2p_l833_1647a4a6e9_3 = local_t2p_l833_1647a4a6e9_3._value if not local_t2p_l833_1647a4a6e9_3._state else local_t2p_l833_1647a4a6e9_3.get()
        local_t2p_l834_20f6b72b5c_4 = local_t2p_l834_20f6b72b5c_4._value if not local_t2p_l834_20f6b72b5c_4._state else local_t2p_l834_20f6b72b5c_4.get()
        local_t2p_l835_11a38ffe53_5 = local_t2p_l835_11a38ffe53_5._value if not local_t2p_l835_11a38ffe53_5._state else local_t2p_l835_11a38ffe53_5.get()
        local_t2p_l836_70b0063153_6 = local_t2p_l836_70b0063153_6._value if not local_t2p_l836_70b0063153_6._state else local_t2p_l836_70b0063153_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c98f66fa13, unit_1cd8e40752bf, unit_5f1acd6a945c, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c98f66fa13:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c98f66fa13 = True
    try:
        value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_8, "handleUnrepresentable", "handleUnrepresentable", True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l833_1647a4a6e9_3
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l834_20f6b72b5c_4
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l835_11a38ffe53_5
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l836_70b0063153_6
        value_18 = _Cell(value_17)
        value_19 = "BigInt cannot be represented in JSON Schema"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_12, value_14, value_16, value_18, value_21], 5)
        local_t2p_l837_b176fe1916_22 = _Cell(value_22)
        value_24 = local_t2p_l837_b176fe1916_22
        value_25 = value_24
        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_25, "handleUnrepresentable", True, True)
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_27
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
    _leaf_result = None
    value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_8
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c2265b29a3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c2265b29a3(state, local_t2p_l998_cf72a4614e_0, local_t2p_l999_3cd42adecc_1, local_t2p_l1000_690feb8b54_2, local_t2p_l1001_6a48753693_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c2265b29a3"
    if not _by_value:
        local_t2p_l998_cf72a4614e_0 = local_t2p_l998_cf72a4614e_0._value if not local_t2p_l998_cf72a4614e_0._state else local_t2p_l998_cf72a4614e_0.get()
        local_t2p_l999_3cd42adecc_1 = local_t2p_l999_3cd42adecc_1._value if not local_t2p_l999_3cd42adecc_1._state else local_t2p_l999_3cd42adecc_1.get()
        local_t2p_l1001_6a48753693_3 = local_t2p_l1001_6a48753693_3._value if not local_t2p_l1001_6a48753693_3._state else local_t2p_l1001_6a48753693_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c2265b29a3, unit_3608efc98909, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c2265b29a3:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_e as unit_3608efc98909
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c2265b29a3 = True
    try:
        value_5 = local_t2p_l1001_6a48753693_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l998_cf72a4614e_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l999_3cd42adecc_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1001_6a48753693_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1001_6a48753693_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l1001_6a48753693_3
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 2.0, True)
        value_18 = local_t2p_l1001_6a48753693_3
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 3.0, True)
        value_20 = _Cell(value_19)
        value_21 = unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_513e0063b8(state, value_6, value_8, value_10, value_12, value_15, value_17, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8f9f5c9c34 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8f9f5c9c34(state, local_t2p_l1575_20a0f2bf0e_0, local_t2p_l1576_0335a5efcf_1, local_t2p_l1577_59efa7a20f_2, local_t2p_l1578_7ac6d9586f_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8f9f5c9c34"
    if not _by_value:
        local_t2p_l1575_20a0f2bf0e_0 = local_t2p_l1575_20a0f2bf0e_0._value if not local_t2p_l1575_20a0f2bf0e_0._state else local_t2p_l1575_20a0f2bf0e_0.get()
        local_t2p_l1576_0335a5efcf_1 = local_t2p_l1576_0335a5efcf_1._value if not local_t2p_l1576_0335a5efcf_1._state else local_t2p_l1576_0335a5efcf_1.get()
        local_t2p_l1578_7ac6d9586f_3 = local_t2p_l1578_7ac6d9586f_3._value if not local_t2p_l1578_7ac6d9586f_3._state else local_t2p_l1578_7ac6d9586f_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f9f5c9c34, unit_51fda80c043a, unit_e3a01217c215
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f9f5c9c34:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_f as unit_e3a01217c215
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f9f5c9c34 = True
    try:
        value_5 = local_t2p_l1576_0335a5efcf_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1578_7ac6d9586f_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1575_20a0f2bf0e_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1578_7ac6d9586f_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1578_7ac6d9586f_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l1578_7ac6d9586f_3
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 2.0, True)
        value_18 = unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_8d9337f5fe(state, value_6, value_8, value_10, value_12, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6eeaf26341 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6eeaf26341(state, local_t2p_l1579_8206e46504_0, local_t2p_l1580_1909955480_1, local_t2p_l1581_2d87df055c_2, local_t2p_l1582_c8f5bd2fef_3, local_t2p_l1583_a645ce4491_4, local_t2p_l1584_dc044e874b_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6eeaf26341"
    if not _by_value:
        local_t2p_l1579_8206e46504_0 = local_t2p_l1579_8206e46504_0._value if not local_t2p_l1579_8206e46504_0._state else local_t2p_l1579_8206e46504_0.get()
        local_t2p_l1580_1909955480_1 = local_t2p_l1580_1909955480_1._value if not local_t2p_l1580_1909955480_1._state else local_t2p_l1580_1909955480_1.get()
        local_t2p_l1584_dc044e874b_5 = local_t2p_l1584_dc044e874b_5._value if not local_t2p_l1584_dc044e874b_5._state else local_t2p_l1584_dc044e874b_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6eeaf26341, unit_73e301235121, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6eeaf26341:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6eeaf26341 = True
    try:
        def value_7():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_8f9f5c9c34(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_7()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_8f9f5c9c34, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_8f9f5c9c34), (state, ))
        value_8 = value_7()
        value_9 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_json_schema_processors_js:21968", "stringifyKeyNames", 3.0, "function stringifyKeyNames(bySchema, json, visited) {\n    // an extracted key that rewrites cannot go on sharing its definition — the string form a key position needs is not the number form every other reference wants — so it inlines. One that does not rewrite keeps the `$ref`.\n    if (json.$ref) {\n        // a recursive key holds its own reference inside its definition, so a node already on the path is left alone rather than resolved again\n        if (visited.has(json))\n            return json;\n        visited.add(json);\n        const def = bySchema.get(json)?.def;\n        if (!def)\n            return json;\n        const inlined = stringifyKeyNames(bySchema, def, visited);\n        return inlined === def ? json : inlined;\n    }\n    for (const keyword of [\"anyOf\", \"oneOf\"]) {\n        const branches = json[keyword];\n        if (!Array.isArray(branches))\n            continue;\n        const mapped = branches.map((branch) => stringifyKeyNames(bySchema, branch, visited));\n        // rebuilding regardless would detach a key that had nothing to re-express, dropping its `$ref` and leaking the internal `id`\n        if (mapped.some((branch, i) => branch !== branches[i]))\n            json = { ...json, [keyword]: mapped };\n    }\n    // a member that already admits a string leaves the key unconstrained, so the node's own type re-expresses only when every member is numeric\n    const types = Array.isArray(json.type) ? json.type : [json.type];\n    const numericType = !types.includes(\"string\") && types.some((t) => t === \"number\" || t === \"integer\");\n    // a heterogeneous key carries no type at all, so its numeric members are caught here instead\n    const values = json.enum ?? (json.const !== undefined ? [json.const] : undefined);\n    if (!numericType && !values?.some((v) => typeof v === \"number\"))\n        return json;\n    const { minimum, maximum, exclusiveMinimum, exclusiveMaximum, multipleOf, format, id, ...rest } = json;\n    if (rest.enum)\n        rest.enum = rest.enum.map((v) => (typeof v === \"number\" ? String(v) : v));\n    else if (typeof rest.const === \"number\")\n        rest.const = String(rest.const);\n    // a heterogeneous key keeps its absent type: the stringified members already say what a key may be\n    if (!numericType)\n        return rest;\n    rest.type = \"string\";\n    if (!values)\n        rest.pattern = (types.includes(\"number\") ? regexes.number : regexes.integer).source;\n    return rest;\n}", True, True, value_8, True)
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = local_t2p_l1579_8206e46504_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1584_dc044e874b_5
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1580_1909955480_1
        value_16 = _Cell(value_15)
        value_17 = _Vector([value_12, value_14, value_16], 3)
        local_t2p_l1585_321631bf4c_17 = _Cell(value_17)
        value_19 = local_t2p_l1585_321631bf4c_17
        value_20 = value_19
        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_9, value_10, value_20, "stringifyKeyNames", True, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8aab908260 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8aab908260(state, local_t2p_l1629_225115dc4e_0, local_t2p_l1630_53c0918757_1, local_t2p_l1631_2c12d76c13_2, local_t2p_l1632_02766829db_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8aab908260"
    if not _by_value:
        local_t2p_l1629_225115dc4e_0 = local_t2p_l1629_225115dc4e_0._value if not local_t2p_l1629_225115dc4e_0._state else local_t2p_l1629_225115dc4e_0.get()
        local_t2p_l1630_53c0918757_1 = local_t2p_l1630_53c0918757_1._value if not local_t2p_l1630_53c0918757_1._state else local_t2p_l1630_53c0918757_1.get()
        local_t2p_l1632_02766829db_3 = local_t2p_l1632_02766829db_3._value if not local_t2p_l1632_02766829db_3._state else local_t2p_l1632_02766829db_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8aab908260, unit_51fda80c043a, unit_8372636341b8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8aab908260:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_5 as unit_8372636341b8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8aab908260 = True
    try:
        value_5 = local_t2p_l1630_53c0918757_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1632_02766829db_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1629_225115dc4e_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1632_02766829db_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_6cc22ae92f(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ef343372c7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ef343372c7(state, local_t2p_l1648_8c5590b543_0, local_t2p_l1649_35b3f8847f_1, local_t2p_l1650_2056037574_2, local_t2p_l1651_c6cff4643a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ef343372c7"
    if not _by_value:
        local_t2p_l1648_8c5590b543_0 = local_t2p_l1648_8c5590b543_0._value if not local_t2p_l1648_8c5590b543_0._state else local_t2p_l1648_8c5590b543_0.get()
        local_t2p_l1649_35b3f8847f_1 = local_t2p_l1649_35b3f8847f_1._value if not local_t2p_l1649_35b3f8847f_1._state else local_t2p_l1649_35b3f8847f_1.get()
        local_t2p_l1651_c6cff4643a_3 = local_t2p_l1651_c6cff4643a_3._value if not local_t2p_l1651_c6cff4643a_3._state else local_t2p_l1651_c6cff4643a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef343372c7, unit_51fda80c043a, unit_8372636341b8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef343372c7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_5 as unit_8372636341b8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef343372c7 = True
    try:
        value_5 = local_t2p_l1651_c6cff4643a_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1648_8c5590b543_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1649_35b3f8847f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1651_c6cff4643a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_b6dd8c6796(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_768572c004 = False
def fn____npm_cache_packages_e149b34141797f1bdf_768572c004(state, local_t2p_l1784_efa9f9f464_0, local_t2p_l1785_f7aec42a27_1, local_t2p_l1786_18075c2c29_2, local_t2p_l1787_4c4167fdca_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_768572c004"
    if not _by_value:
        local_t2p_l1784_efa9f9f464_0 = local_t2p_l1784_efa9f9f464_0._value if not local_t2p_l1784_efa9f9f464_0._state else local_t2p_l1784_efa9f9f464_0.get()
        local_t2p_l1785_f7aec42a27_1 = local_t2p_l1785_f7aec42a27_1._value if not local_t2p_l1785_f7aec42a27_1._state else local_t2p_l1785_f7aec42a27_1.get()
        local_t2p_l1787_4c4167fdca_3 = local_t2p_l1787_4c4167fdca_3._value if not local_t2p_l1787_4c4167fdca_3._state else local_t2p_l1787_4c4167fdca_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_768572c004, unit_2e1e15b8e991, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_768572c004:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_6 as unit_2e1e15b8e991
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_768572c004 = True
    try:
        value_5 = local_t2p_l1787_4c4167fdca_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1784_efa9f9f464_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1785_f7aec42a27_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1787_4c4167fdca_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1787_4c4167fdca_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1787_4c4167fdca_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l1787_4c4167fdca_3
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 3.0, True)
        value_20 = unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_0c62b2b580(state, value_6, value_8, value_10, value_12, value_14, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4ead4306e2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4ead4306e2(state, local_t2p_l1788_4e6c2848ab_0, local_t2p_l1789_cf36b144ac_1, local_t2p_l1790_450274f35e_2, local_t2p_l1791_50f7ecbecc_3, local_t2p_l1792_aca0c38372_4, local_t2p_l1793_b2f3ee854f_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4ead4306e2"
    if not _by_value:
        local_t2p_l1788_4e6c2848ab_0 = local_t2p_l1788_4e6c2848ab_0._value if not local_t2p_l1788_4e6c2848ab_0._state else local_t2p_l1788_4e6c2848ab_0.get()
        local_t2p_l1793_b2f3ee854f_5 = local_t2p_l1793_b2f3ee854f_5._value if not local_t2p_l1793_b2f3ee854f_5._state else local_t2p_l1793_b2f3ee854f_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ead4306e2, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ead4306e2:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ead4306e2 = True
    try:
        value_7 = local_t2p_l1793_b2f3ee854f_5
        value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_7, True)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = "bigint"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_10, value_12, True)
        value_14 = not (value_13)
        value_15 = value_14
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        if value_17:
            value_18 = local_t2p_l1793_b2f3ee854f_5
            return value_18
        else:
            pass
        value_19 = True
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
        local_t2p_l1794_f965f68674_20 = value_20
        value_22 = local_t2p_l1788_4e6c2848ab_0
        value_23 = local_t2p_l1794_f965f68674_20
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_22, value_23, True)
        value_25 = local_t2p_l1794_f965f68674_20
        value_26 = value_25
        value_27 = value_26
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        return value_28
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_29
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
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_43a859fb72
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8428fc29e9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8428fc29e9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8428fc29e9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8428fc29e9, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8428fc29e9:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8428fc29e9 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_331f0c5819
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_19daa737be = False
def fn____npm_cache_packages_e149b34141797f1bdf_19daa737be(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_19daa737be"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_19daa737be, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_19daa737be:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_19daa737be = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9d08c8f596
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_93da360c4c = False
def fn____npm_cache_packages_e149b34141797f1bdf_93da360c4c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_93da360c4c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_93da360c4c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_93da360c4c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_93da360c4c = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "nullProcessor", False, True)
        return value_1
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
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "successProcessor", False, True)
        return value_1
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
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "mapProcessor", False, True)
        return value_1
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
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "objectProcessor", False, True)
        return value_1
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
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "unionProcessor", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
