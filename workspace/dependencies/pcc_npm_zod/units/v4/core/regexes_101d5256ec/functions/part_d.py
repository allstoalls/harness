# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_990679d05b = False
def fn____npm_cache_packages_e149b34141797f1bdf_990679d05b(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2, local_t2p_l24_80c640f929_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_990679d05b"
    if not _by_value:
        local_t2p_l24_80c640f929_3 = local_t2p_l24_80c640f929_3._value if not local_t2p_l24_80c640f929_3._state else local_t2p_l24_80c640f929_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_990679d05b, unit_73e301235121, unit_9418e6777684, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_990679d05b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_c as unit_9418e6777684
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_990679d05b = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "RegExp", True, True)
        value_6 = "^"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        def value_8():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_1b8ce3e1e1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_8()
            return _Function(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_1b8ce3e1e1, invoke, clone, state._function_code(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_1b8ce3e1e1), (state, ))
        value_9 = value_8()
        value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:8201", "timeSource", 1.0, "function timeSource(args) {\n    const hhmm = `(?:[01]\\\\d|2[0-3]):[0-5]\\\\d`;\n    const regex = typeof args.precision === \"number\"\n        ? args.precision === -1\n            ? `${hhmm}`\n            : args.precision === 0\n                ? `${hhmm}:[0-5]\\\\d`\n                : `${hhmm}:[0-5]\\\\d\\\\.\\\\d{${args.precision}}`\n        : args.seconds\n            ? `${hhmm}:[0-5]\\\\d(?:\\\\.\\\\d+)?`\n            : `${hhmm}(?::[0-5]\\\\d(?:\\\\.\\\\d+)?)?`;\n    return regex;\n}", True, True, value_9, True)
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = local_t2p_l24_80c640f929_3
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_13], 1)
        local_t2p_l25_e68f9c066f_14 = _Cell(value_14)
        value_16 = local_t2p_l25_e68f9c066f_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_10, value_11, value_17, "timeSource", True, True)
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_18, True)
        value_20 = "$"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_19, value_21, True)
        value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_7, value_22, True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l26_3953cfda15_25 = _Cell(value_25)
        value_27 = local_t2p_l26_3953cfda15_25
        value_28 = value_27
        value_29 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_5, value_28, True)
        return value_29
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_30
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7983624a46 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7983624a46(state, local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1, local_t2p_l78_74f2c69a00_2, local_t2p_l79_e582939d8a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7983624a46"
    if not _by_value:
        local_t2p_l79_e582939d8a_3 = local_t2p_l79_e582939d8a_3._value if not local_t2p_l79_e582939d8a_3._state else local_t2p_l79_e582939d8a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7983624a46, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_e6652cdee45c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7983624a46:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7983624a46 = True
    try:
        value_5 = local_t2p_l79_e582939d8a_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_5, True)
        value_7 = not (value_6)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        if value_10:
            value_11 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^([0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[1-8][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}|00000000-0000-0000-0000-000000000000|ffffffff-ffff-ffff-ffff-ffffffffffff)$/", True)
            return value_11
        else:
            pass
        value_12 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "RegExp", True, True)
        value_13 = "^([0-9a-fA-F]{8}-[0-9a-fA-F]{4}-"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = local_t2p_l79_e582939d8a_3
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_15, True)
        value_17 = "[0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12})$"
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_16, value_18, True)
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_14, value_19, True)
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l80_57d75c6e32_22 = _Cell(value_22)
        value_24 = local_t2p_l80_57d75c6e32_22
        value_25 = value_24
        value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_12, value_25, True)
        return value_26
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_553dc35d59 = False
def fn____npm_cache_packages_e149b34141797f1bdf_553dc35d59(state, local_t2p_l96_15cb31a92e_0, local_t2p_l97_710aa6b62f_1, local_t2p_l98_fb80d8a83a_2, local_t2p_l99_92f082e013_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_553dc35d59"
    if not _by_value:
        local_t2p_l96_15cb31a92e_0 = local_t2p_l96_15cb31a92e_0._value if not local_t2p_l96_15cb31a92e_0._state else local_t2p_l96_15cb31a92e_0.get()
        local_t2p_l97_710aa6b62f_1 = local_t2p_l97_710aa6b62f_1._value if not local_t2p_l97_710aa6b62f_1._state else local_t2p_l97_710aa6b62f_1.get()
        local_t2p_l99_92f082e013_3 = local_t2p_l99_92f082e013_3._value if not local_t2p_l99_92f082e013_3._state else local_t2p_l99_92f082e013_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_553dc35d59, unit_51fda80c043a, unit_b831b87eabba
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_553dc35d59:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_b as unit_b831b87eabba
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_553dc35d59 = True
    try:
        value_5 = local_t2p_l99_92f082e013_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l96_15cb31a92e_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l97_710aa6b62f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l99_92f082e013_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_b831b87eabba.fn____npm_cache_packages_e149b34141797f1bdf_69650da5d8(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a5f9e7d5c5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a5f9e7d5c5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a5f9e7d5c5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5f9e7d5c5, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5f9e7d5c5:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5f9e7d5c5 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_b3c54b583d
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d142026c5f = False
def fn____npm_cache_packages_e149b34141797f1bdf_d142026c5f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d142026c5f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d142026c5f, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d142026c5f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d142026c5f = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ksuid", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_de66df61e6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_de66df61e6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_de66df61e6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_de66df61e6, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_de66df61e6:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_de66df61e6 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "cidrv6", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_694161c166 = False
def fn____npm_cache_packages_e149b34141797f1bdf_694161c166(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_694161c166"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_694161c166, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_694161c166:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_694161c166 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "httpProtocol", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_61c485764e = False
def fn____npm_cache_packages_e149b34141797f1bdf_61c485764e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_61c485764e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_61c485764e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_61c485764e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_61c485764e = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_undefined", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1a3b1a14b3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1a3b1a14b3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1a3b1a14b3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a3b1a14b3, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a3b1a14b3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a3b1a14b3 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "sha256_hex", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
