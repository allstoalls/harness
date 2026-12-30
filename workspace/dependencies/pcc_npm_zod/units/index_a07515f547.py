# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
def fn____npm_cache_packages_e149b34141797f1bdf_88af830650(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_88af830650"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6d95a3e1d3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6d95a3e1d3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6d95a3e1d3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d95a3e1d3, unit_da7c34de9047
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d95a3e1d3:
        from pcc_npm_zod.units.v4.classic import external_cf474756bc as unit_da7c34de9047
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d95a3e1d3 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_1597e3a31d
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_1597e3a31d
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_2, value_4], 2)
        local_t2p_l1_135d58562b_5 = _Cell(value_5)
        value_7 = local_t2p_l1_135d58562b_5
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c891ed26ca = False
def fn____npm_cache_packages_e149b34141797f1bdf_c891ed26ca(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c891ed26ca"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c891ed26ca, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c891ed26ca:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c891ed26ca = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c884340ff4
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_c884340ff4
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_c884340ff4
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9757854110 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9757854110(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9757854110"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9757854110, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9757854110:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9757854110 = True
    try:
        def value_1():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_b9d52fe9af(state)
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b9d52fe9af, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b9d52fe9af), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_b9d52fe9af(state)
            def clone():
                return value_5()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b9d52fe9af, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b9d52fe9af), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleNamespa_fe9f61f099(state, "z", value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_b9d52fe9af(state)
            def clone():
                return value_9()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b9d52fe9af, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b9d52fe9af), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleNamespa_fe9f61f099(state, "default", value_10, True)
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_4, value_8, value_12], 3)
        local_t2p_l2_2f5406a576_13 = _Cell(value_13)
        value_15 = local_t2p_l2_2f5406a576_13
        return value_15
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_03dcfbea5a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_03dcfbea5a"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l3_4724bf89c3_1 = _Cell(value_1)
        value_3 = local_t2p_l3_4724bf89c3_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b9d52fe9af = False
def fn____npm_cache_packages_e149b34141797f1bdf_b9d52fe9af(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b9d52fe9af"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b9d52fe9af, unit_da7c34de9047
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b9d52fe9af:
        from pcc_npm_zod.units.v4.classic import external_cf474756bc as unit_da7c34de9047
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b9d52fe9af = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_1597e3a31d
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____npm_cache_packages_e149b34141797f1bdf_14b579bab1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_14b579bab1"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c884340ff4
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_586f2bfd8f = False
def fn____npm_cache_packages_e149b34141797f1bdf_586f2bfd8f(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_586f2bfd8f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_586f2bfd8f, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_586f2bfd8f:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_586f2bfd8f = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c884340ff4
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_6d95a3e1d3(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_6d95a3e1d3, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_6d95a3e1d3), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_88af830650(state)
            def clone():
                return value_4()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_88af830650, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_88af830650), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_c884340ff4
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_9757854110(state)
            def clone():
                return value_8()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_9757854110, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_9757854110), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_03dcfbea5a(state)
            def clone():
                return value_10()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_03dcfbea5a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_03dcfbea5a), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_415e50e571 = False
def fn____npm_cache_packages_e149b34141797f1bdf_415e50e571(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_415e50e571"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_415e50e571, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_415e50e571:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_415e50e571 = True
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

def fn____npm_cache_packages_e149b34141797f1bdf_c93ae0ceea(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c93ae0ceea"
    try:
        value_1 = fn____npm_cache_packages_e149b34141797f1bdf_586f2bfd8f(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
