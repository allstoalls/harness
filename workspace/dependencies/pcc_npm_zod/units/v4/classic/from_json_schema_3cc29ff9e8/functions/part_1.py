# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_178a193a75 = False
def fn____npm_cache_packages_e149b34141797f1bdf_178a193a75(state, local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1, local_t2p_l10_bfb1783f2d_2, local_t2p_l11_3de17e38ad_3, local_t2p_l12_ce5cecb714_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_178a193a75"
    if not _by_value:
        local_t2p_l11_3de17e38ad_3 = local_t2p_l11_3de17e38ad_3._value if not local_t2p_l11_3de17e38ad_3._state else local_t2p_l11_3de17e38ad_3.get()
        local_t2p_l12_ce5cecb714_4 = local_t2p_l12_ce5cecb714_4._value if not local_t2p_l12_ce5cecb714_4._state else local_t2p_l12_ce5cecb714_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_178a193a75, unit_025fc604b542, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_178a193a75:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_5 as unit_025fc604b542
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_178a193a75 = True
    try:
        value_6 = local_t2p_l11_3de17e38ad_3
        local_t2p_l13_7c5e0b83ce_6 = value_6
        value_8 = local_t2p_l13_7c5e0b83ce_6
        value_9 = "map"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l14_1e0578a88a_11 = value_11
        value_13 = local_t2p_l13_7c5e0b83ce_6
        value_14 = local_t2p_l14_1e0578a88a_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l15_c11a0aeb31_15 = value_15
        value_17 = local_t2p_l15_c11a0aeb31_15
        value_18 = local_t2p_l13_7c5e0b83ce_6
        value_19 = local_t2p_l14_1e0578a88a_11
        value_20 = local_t2p_l12_ce5cecb714_4
        value_21 = _Cell(value_20)
        def value_22(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_025fc604b542.fn____npm_cache_packages_e149b34141797f1bdf_31eb4811cf(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                return value_22(value_25)
            return _Function(unit_025fc604b542.fn____npm_cache_packages_e149b34141797f1bdf_31eb4811cf, invoke, clone, state._function_code(unit_025fc604b542.fn____npm_cache_packages_e149b34141797f1bdf_31eb4811cf), (state, capture0,))
        value_26 = value_22(value_21)
        value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "(item, index) => (index < minItems ? item : item.optional())", False, True, value_26, True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_28], 1)
        local_t2p_l16_0ee134e0ea_29 = _Cell(value_29)
        value_31 = local_t2p_l16_0ee134e0ea_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_32, True)
        value_34 = value_33
        return value_34
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_35
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a35a2c82f8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a35a2c82f8(state, local_t2p_l1243_5b54c06045_0, local_t2p_l1244_e0127f2446_1, local_t2p_l1245_da2743213b_2, local_t2p_l1246_5287da8115_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a35a2c82f8"
    if not _by_value:
        local_t2p_l1243_5b54c06045_0 = local_t2p_l1243_5b54c06045_0._value if not local_t2p_l1243_5b54c06045_0._state else local_t2p_l1243_5b54c06045_0.get()
        local_t2p_l1244_e0127f2446_1 = local_t2p_l1244_e0127f2446_1._value if not local_t2p_l1244_e0127f2446_1._state else local_t2p_l1244_e0127f2446_1.get()
        local_t2p_l1246_5287da8115_3 = local_t2p_l1246_5287da8115_3._value if not local_t2p_l1246_5287da8115_3._state else local_t2p_l1246_5287da8115_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a35a2c82f8, unit_51fda80c043a, unit_a5e19b484e82
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a35a2c82f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_9 as unit_a5e19b484e82
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a35a2c82f8 = True
    try:
        value_5 = local_t2p_l1244_e0127f2446_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1246_5287da8115_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1243_5b54c06045_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1246_5287da8115_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1246_5287da8115_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_a5e19b484e82.fn____npm_cache_packages_e149b34141797f1bdf_414efc48d3(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_77cef8c982 = False
def fn____npm_cache_packages_e149b34141797f1bdf_77cef8c982(state, local_t2p_l1544_fd520a9449_0, local_t2p_l1545_5900c977cb_1, local_t2p_l1546_4e29da307b_2, local_t2p_l1547_fc82b9e6d7_3, local_t2p_l1548_6a253081ef_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_77cef8c982"
    if not _by_value:
        local_t2p_l1544_fd520a9449_0 = local_t2p_l1544_fd520a9449_0._value if not local_t2p_l1544_fd520a9449_0._state else local_t2p_l1544_fd520a9449_0.get()
        local_t2p_l1545_5900c977cb_1 = local_t2p_l1545_5900c977cb_1._value if not local_t2p_l1545_5900c977cb_1._state else local_t2p_l1545_5900c977cb_1.get()
        local_t2p_l1546_4e29da307b_2 = local_t2p_l1546_4e29da307b_2._value if not local_t2p_l1546_4e29da307b_2._state else local_t2p_l1546_4e29da307b_2.get()
        local_t2p_l1548_6a253081ef_4 = local_t2p_l1548_6a253081ef_4._value if not local_t2p_l1548_6a253081ef_4._state else local_t2p_l1548_6a253081ef_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_77cef8c982, unit_51fda80c043a, unit_a0145784101d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_77cef8c982:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_3 as unit_a0145784101d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_77cef8c982 = True
    try:
        value_6 = local_t2p_l1544_fd520a9449_0
        value_7 = local_t2p_l1548_6a253081ef_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1545_5900c977cb_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1546_4e29da307b_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1548_6a253081ef_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_a0145784101d.fn____npm_cache_packages_e149b34141797f1bdf_9d7b62b011(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c8d3362603 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c8d3362603(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c8d3362603"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c8d3362603, unit_2b3d16df7014, unit_5f1acd6a945c, unit_7295bc8043cf, unit_a30dd35574e2, unit_e59b7b5ab8ee, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c8d3362603:
        from pcc_npm_zod.units.v4.classic import from_json_schema_3cc29ff9e8 as unit_2b3d16df7014
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_f as unit_7295bc8043cf
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_e as unit_a30dd35574e2
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_7 as unit_e59b7b5ab8ee
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c8d3362603 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9049425792
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_e59b7b5ab8ee.fn____npm_cache_packages_e149b34141797f1bdf_2e05fa98e0(state)
            def clone():
                return value_2()
            return _Function(unit_e59b7b5ab8ee.fn____npm_cache_packages_e149b34141797f1bdf_2e05fa98e0, invoke, clone, state._function_code(unit_e59b7b5ab8ee.fn____npm_cache_packages_e149b34141797f1bdf_2e05fa98e0), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_7295bc8043cf.fn____npm_cache_packages_e149b34141797f1bdf_bfe3bc1dfb(state)
            def clone():
                return value_4()
            return _Function(unit_7295bc8043cf.fn____npm_cache_packages_e149b34141797f1bdf_bfe3bc1dfb, invoke, clone, state._function_code(unit_7295bc8043cf.fn____npm_cache_packages_e149b34141797f1bdf_bfe3bc1dfb), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_9049425792
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c935f68bd4(state)
            def clone():
                return value_8()
            return _Function(unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c935f68bd4, invoke, clone, state._function_code(unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c935f68bd4), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_e59b7b5ab8ee.fn____npm_cache_packages_e149b34141797f1bdf_65a2f23eb0(state)
            def clone():
                return value_10()
            return _Function(unit_e59b7b5ab8ee.fn____npm_cache_packages_e149b34141797f1bdf_65a2f23eb0, invoke, clone, state._function_code(unit_e59b7b5ab8ee.fn____npm_cache_packages_e149b34141797f1bdf_65a2f23eb0), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0fb20b3616 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0fb20b3616(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0fb20b3616"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0fb20b3616, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0fb20b3616:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0fb20b3616 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "SCHEMA_KEYWORDS", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f9de5ab50c = False
def fn____npm_cache_packages_e149b34141797f1bdf_f9de5ab50c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f9de5ab50c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9de5ab50c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9de5ab50c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9de5ab50c = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "SCHEMA_MAP_KEYWORDS", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_82072bdefc = False
def fn____npm_cache_packages_e149b34141797f1bdf_82072bdefc(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_82072bdefc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_82072bdefc, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_82072bdefc:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_82072bdefc = True
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value
