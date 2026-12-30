# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_1e97d1230f = False
def fn____npm_cache_packages_e149b34141797f1bdf_1e97d1230f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1e97d1230f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1e97d1230f, unit_73e301235121, unit_84a3b08d1640
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1e97d1230f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_6 as unit_84a3b08d1640
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1e97d1230f = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_42ca01d542(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_42ca01d542, invoke, clone, state._function_code(unit_84a3b08d1640.fn____npm_cache_packages_e149b34141797f1bdf_42ca01d542), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:8666", "time", 1.0, "function time(args) {\n    return new RegExp(`^${timeSource(args)}$`);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d88588e8f8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d88588e8f8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d88588e8f8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d88588e8f8, unit_73e301235121, unit_b3959dd5d24e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d88588e8f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_1 as unit_b3959dd5d24e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d88588e8f8 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b3959dd5d24e.fn____npm_cache_packages_e149b34141797f1bdf_91c086f3c1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_b3959dd5d24e.fn____npm_cache_packages_e149b34141797f1bdf_91c086f3c1, invoke, clone, state._function_code(unit_b3959dd5d24e.fn____npm_cache_packages_e149b34141797f1bdf_91c086f3c1), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:8797", "datetime", 1.0, "function datetime(args) {\n    const opts = [\"Z\"];\n    // if (args.offset) opts.push(`([+-]\\\\d{2}:\\\\d{2})`);\n    if (args.offset)\n        opts.push(`([+-](?:[01]\\\\d|2[0-3]):[0-5]\\\\d)`);\n    // RFC 3339 mandates seconds wherever the time carries a `Z` or an offset, so only the unqualified form `local` adds may omit them\n    const qualified = `${timeSource({ precision: args.precision, seconds: true })}(?:${opts.join(\"|\")})`;\n    const timeRegex = args.local ? `${qualified}|${timeSource({ precision: args.precision })}` : qualified;\n    return new RegExp(`^${dateSource}T(?:${timeRegex})$`);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_35b5890050 = False
def fn____npm_cache_packages_e149b34141797f1bdf_35b5890050(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_35b5890050"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_35b5890050, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_35b5890050:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_35b5890050 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_259c27839a
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c0da5eec57 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c0da5eec57(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c0da5eec57"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0da5eec57, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0da5eec57:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0da5eec57 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_cdbfd3841d
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cc7bd95e38 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cc7bd95e38(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cc7bd95e38"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cc7bd95e38, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cc7bd95e38:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cc7bd95e38 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ipv4", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2ec0d5a737 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2ec0d5a737(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2ec0d5a737"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2ec0d5a737, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2ec0d5a737:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2ec0d5a737 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ipv6", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d096a9c7b2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d096a9c7b2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d096a9c7b2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d096a9c7b2, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d096a9c7b2:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d096a9c7b2 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "domain", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
