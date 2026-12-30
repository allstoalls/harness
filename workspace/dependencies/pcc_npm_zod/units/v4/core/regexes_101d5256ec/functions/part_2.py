# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_c7847f6455 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c7847f6455(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c7847f6455"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c7847f6455, unit_0fd696333616, unit_73e301235121, unit_9cf40e83cb9a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c7847f6455:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c7847f6455 = True
    try:
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "RegExp", True, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_07535703ec
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_5, "_emoji", True)
        value_7 = _Cell(value_6)
        value_8 = "u"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_7, value_10], 2)
        local_t2p_l9_48b1474cb7_11 = _Cell(value_11)
        value_13 = local_t2p_l9_48b1474cb7_11
        value_14 = value_13
        value_15 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_4, value_14, True)
        return value_15
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_90ae9a31d7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_90ae9a31d7(state, local_t2p_l48_6e13c3f6c3_0, local_t2p_l49_dfa465f779_1, local_t2p_l50_a93244f920_2, local_t2p_l51_495981ac44_3, local_t2p_l52_4223434bf1_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_90ae9a31d7"
    if not _by_value:
        local_t2p_l51_495981ac44_3 = local_t2p_l51_495981ac44_3._value if not local_t2p_l51_495981ac44_3._state else local_t2p_l51_495981ac44_3.get()
        local_t2p_l52_4223434bf1_4 = local_t2p_l52_4223434bf1_4._value if not local_t2p_l52_4223434bf1_4._state else local_t2p_l52_4223434bf1_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_90ae9a31d7, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_90ae9a31d7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_90ae9a31d7 = True
    try:
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "RegExp", True, True)
        value_7 = "^[A-Za-z0-9+/]{"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = local_t2p_l51_495981ac44_3
        value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_9, True)
        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_8, value_10, True)
        value_12 = "}"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = local_t2p_l52_4223434bf1_4
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_14, True)
        value_16 = "$"
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_15, value_17, True)
        value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_13, value_18, True)
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_11, value_19, True)
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l53_5fc9cb59f5_22 = _Cell(value_22)
        value_24 = local_t2p_l53_5fc9cb59f5_22
        value_25 = value_24
        value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_25, True)
        return value_26
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_994f0a12d8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_994f0a12d8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_994f0a12d8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_994f0a12d8, unit_73e301235121, unit_9418e6777684
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_994f0a12d8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.regexes_101d5256ec.functions import part_c as unit_9418e6777684
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_994f0a12d8 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_2377a4c70b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_2377a4c70b, invoke, clone, state._function_code(unit_9418e6777684.fn____npm_cache_packages_e149b34141797f1bdf_2377a4c70b), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_regexes_js:3926", "emoji", 0.0, "function emoji() {\n    return new RegExp(_emoji, \"u\");\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_517df34d0b = False
def fn____npm_cache_packages_e149b34141797f1bdf_517df34d0b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_517df34d0b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_517df34d0b, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_517df34d0b:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_517df34d0b = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d6ca96930e
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_30b5b4c4c7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_30b5b4c4c7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_30b5b4c4c7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_30b5b4c4c7, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_30b5b4c4c7:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_30b5b4c4c7 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_a3468c81be
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1c00aaafa5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1c00aaafa5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1c00aaafa5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c00aaafa5, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c00aaafa5:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c00aaafa5 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_f956e1233c
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fde3ef410c = False
def fn____npm_cache_packages_e149b34141797f1bdf_fde3ef410c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fde3ef410c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fde3ef410c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fde3ef410c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fde3ef410c = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ulid", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_73b5c00094 = False
def fn____npm_cache_packages_e149b34141797f1bdf_73b5c00094(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_73b5c00094"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_73b5c00094, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_73b5c00094:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_73b5c00094 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "guid", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7489e6cc76 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7489e6cc76(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7489e6cc76"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7489e6cc76, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7489e6cc76:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7489e6cc76 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "uuid", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d2457fbfa3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d2457fbfa3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d2457fbfa3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2457fbfa3, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2457fbfa3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2457fbfa3 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_emoji", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6e07e242fd = False
def fn____npm_cache_packages_e149b34141797f1bdf_6e07e242fd(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6e07e242fd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e07e242fd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e07e242fd:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e07e242fd = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "uppercase", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1a1d79b77a = False
def fn____npm_cache_packages_e149b34141797f1bdf_1a1d79b77a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1a1d79b77a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a1d79b77a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a1d79b77a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a1d79b77a = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "sha1_base64", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_94df289e42 = False
def fn____npm_cache_packages_e149b34141797f1bdf_94df289e42(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_94df289e42"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_94df289e42, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_94df289e42:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_94df289e42 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "sha384_base64url", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
