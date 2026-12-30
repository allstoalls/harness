# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_e1209f4c0d = False
def fn____npm_cache_packages_e149b34141797f1bdf_e1209f4c0d(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e1209f4c0d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e1209f4c0d, unit_232313f05355, unit_7b3fe7ddb961, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e1209f4c0d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e1209f4c0d = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_34bb6c7328
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1_135d58562b_2 = value_2
        value_4 = local_t2p_l1_135d58562b_2
        value_5 = 4.0
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_5,))
        value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_4, "major", value_6, True)
        value_8 = local_t2p_l1_135d58562b_2
        value_9 = 6.0
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_8, "minor", value_10, True)
        value_12 = local_t2p_l1_135d58562b_2
        value_13 = 6.0
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_12, "patch", value_14, True)
        value_16 = local_t2p_l1_135d58562b_2
        value_17 = value_16
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_17, True)
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_f997251170(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f997251170"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l2_2f5406a576_1 = _Cell(value_1)
        value_3 = local_t2p_l2_2f5406a576_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ae9eac7f3b = False
def fn____npm_cache_packages_e149b34141797f1bdf_ae9eac7f3b(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ae9eac7f3b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ae9eac7f3b, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ae9eac7f3b:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ae9eac7f3b = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_6b839e4cc7
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_6b839e4cc7
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_6b839e4cc7
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4dabcb8851 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4dabcb8851(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4dabcb8851"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4dabcb8851, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4dabcb8851:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4dabcb8851 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_6b839e4cc7
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_318cd6d41e(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_318cd6d41e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_318cd6d41e), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "version", value_1, "version_13", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_5], 1)
        local_t2p_l3_4724bf89c3_6 = _Cell(value_6)
        value_8 = local_t2p_l3_4724bf89c3_6
        return value_8
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_55330ebd3b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_55330ebd3b"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l4_683efe3e44_1 = _Cell(value_1)
        value_3 = local_t2p_l4_683efe3e44_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_ac6190477e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ac6190477e"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_6b839e4cc7
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_318cd6d41e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_318cd6d41e"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_34bb6c7328
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ddfbf5a661 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ddfbf5a661(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ddfbf5a661"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ddfbf5a661, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ddfbf5a661:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ddfbf5a661 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_6b839e4cc7
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_f997251170(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_f997251170, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_f997251170), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_e1209f4c0d(state)
            def clone():
                return value_4()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_e1209f4c0d, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_e1209f4c0d), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_6b839e4cc7
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_4dabcb8851(state)
            def clone():
                return value_8()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_4dabcb8851, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_4dabcb8851), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_55330ebd3b(state)
            def clone():
                return value_10()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_55330ebd3b, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_55330ebd3b), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cba300438f = False
def fn____npm_cache_packages_e149b34141797f1bdf_cba300438f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cba300438f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cba300438f, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cba300438f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cba300438f = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "version", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_35de3019bc = False
def fn____npm_cache_packages_e149b34141797f1bdf_35de3019bc(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_35de3019bc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_35de3019bc, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_35de3019bc:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_35de3019bc = True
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

def fn____npm_cache_packages_e149b34141797f1bdf_807a72a77e(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_807a72a77e"
    try:
        value_1 = fn____npm_cache_packages_e149b34141797f1bdf_ddfbf5a661(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
