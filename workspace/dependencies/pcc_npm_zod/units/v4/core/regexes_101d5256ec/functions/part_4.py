# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_e0ab270b54 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e0ab270b54(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e0ab270b54"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e0ab270b54, unit_73e301235121, unit_f897812d1b32
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e0ab270b54:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_9 as unit_f897812d1b32
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e0ab270b54 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_f897812d1b32.fn____npm_cache_packages_e149b34141797f1bdf_8cc5c79886(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_f897812d1b32.fn____npm_cache_packages_e149b34141797f1bdf_8cc5c79886, invoke, clone, state._function_code(unit_f897812d1b32.fn____npm_cache_packages_e149b34141797f1bdf_8cc5c79886), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:518", "nanoidOfLength", 1.0, "function nanoidOfLength(length) {\n    return new RegExp(`^[a-zA-Z0-9_-]{${length}}$`);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8e5a1cf931 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8e5a1cf931(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8e5a1cf931"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e5a1cf931, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e5a1cf931:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e5a1cf931 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_501caa2d29
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c918e50362 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c918e50362(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c918e50362"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c918e50362, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c918e50362:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c918e50362 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_02f674a6ac
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6d2a0a5934 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6d2a0a5934(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6d2a0a5934"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d2a0a5934, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d2a0a5934:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d2a0a5934 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8e24c3bc0d
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_58dd4a267c = False
def fn____npm_cache_packages_e149b34141797f1bdf_58dd4a267c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_58dd4a267c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_58dd4a267c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_58dd4a267c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_58dd4a267c = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "nanoid", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_21eaf6799d = False
def fn____npm_cache_packages_e149b34141797f1bdf_21eaf6799d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_21eaf6799d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_21eaf6799d, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_21eaf6799d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_21eaf6799d = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "e164", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e622ebec3c = False
def fn____npm_cache_packages_e149b34141797f1bdf_e622ebec3c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e622ebec3c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e622ebec3c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e622ebec3c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e622ebec3c = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "dateSource", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d5dd2ed1bc = False
def fn____npm_cache_packages_e149b34141797f1bdf_d5dd2ed1bc(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d5dd2ed1bc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d5dd2ed1bc, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d5dd2ed1bc:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d5dd2ed1bc = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "date", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f82c1e0b4e = False
def fn____npm_cache_packages_e149b34141797f1bdf_f82c1e0b4e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f82c1e0b4e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f82c1e0b4e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f82c1e0b4e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f82c1e0b4e = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "sha512_hex", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
