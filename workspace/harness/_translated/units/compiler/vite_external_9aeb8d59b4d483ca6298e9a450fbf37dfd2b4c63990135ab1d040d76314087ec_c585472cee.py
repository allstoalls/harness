# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_00e4f4bda8 = False
def fn____vite_external_9aeb8d59b4d483ca6298e9a_00e4f4bda8(state) -> None:
    "Generated function: fn____vite_external_9aeb8d59b4d483ca6298e9a_00e4f4bda8"
    global _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_00e4f4bda8, unit_232313f05355, unit_fa6768f26563
    if not _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_00e4f4bda8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_00e4f4bda8 = True
    try:
        value_1 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_0145b26966
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1_135d58562b_2 = value_2
        value_4 = local_t2p_l1_135d58562b_2
        value_5 = value_4
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_5, True)
        return None
    except _Return as returned:
        return returned.value

def fn____vite_external_9aeb8d59b4d483ca6298e9a_fb1d5f85a0(state):
    "Generated function: fn____vite_external_9aeb8d59b4d483ca6298e9a_fb1d5f85a0"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l2_2f5406a576_1 = _Cell(value_1)
        value_3 = local_t2p_l2_2f5406a576_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_8defa438ba = False
def fn____vite_external_9aeb8d59b4d483ca6298e9a_8defa438ba(state) -> None:
    "Generated function: fn____vite_external_9aeb8d59b4d483ca6298e9a_8defa438ba"
    global _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_8defa438ba, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_8defa438ba:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_8defa438ba = True
    try:
        value_1 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_f8706b37b7 = False
def fn____vite_external_9aeb8d59b4d483ca6298e9a_f8706b37b7(state):
    "Generated function: fn____vite_external_9aeb8d59b4d483ca6298e9a_f8706b37b7"
    global _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_f8706b37b7, unit_5f1acd6a945c
    if not _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_f8706b37b7:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_f8706b37b7 = True
    try:
        value_1 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____vite_external_9aeb8d59b4d483ca6298e9a_c05a68670a(state)
            def clone():
                return value_2()
            return _Function(fn____vite_external_9aeb8d59b4d483ca6298e9a_c05a68670a, invoke, clone, state._function_code(fn____vite_external_9aeb8d59b4d483ca6298e9a_c05a68670a), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "default", value_1, "t2p_default_export_value", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_5], 1)
        local_t2p_l3_4724bf89c3_6 = _Cell(value_6)
        value_8 = local_t2p_l3_4724bf89c3_6
        return value_8
        return None
    except _Return as returned:
        return returned.value

def fn____vite_external_9aeb8d59b4d483ca6298e9a_eb48069433(state):
    "Generated function: fn____vite_external_9aeb8d59b4d483ca6298e9a_eb48069433"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l4_683efe3e44_1 = _Cell(value_1)
        value_3 = local_t2p_l4_683efe3e44_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn____vite_external_9aeb8d59b4d483ca6298e9a_8e43d3d6cf(state):
    "Generated function: fn____vite_external_9aeb8d59b4d483ca6298e9a_8e43d3d6cf"
    _leaf_result = None
    value_1 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn____vite_external_9aeb8d59b4d483ca6298e9a_c05a68670a(state):
    "Generated function: fn____vite_external_9aeb8d59b4d483ca6298e9a_c05a68670a"
    _leaf_result = None
    value_1 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_0145b26966
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_4e04542128 = False
def fn____vite_external_9aeb8d59b4d483ca6298e9a_4e04542128(state) -> None:
    "Generated function: fn____vite_external_9aeb8d59b4d483ca6298e9a_4e04542128"
    global _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_4e04542128, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_4e04542128:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_4e04542128 = True
    try:
        value_1 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____vite_external_9aeb8d59b4d483ca6298e9a_fb1d5f85a0(state)
            def clone():
                return value_2()
            return _Function(fn____vite_external_9aeb8d59b4d483ca6298e9a_fb1d5f85a0, invoke, clone, state._function_code(fn____vite_external_9aeb8d59b4d483ca6298e9a_fb1d5f85a0), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn____vite_external_9aeb8d59b4d483ca6298e9a_00e4f4bda8(state)
            def clone():
                return value_4()
            return _Function(fn____vite_external_9aeb8d59b4d483ca6298e9a_00e4f4bda8, invoke, clone, state._function_code(fn____vite_external_9aeb8d59b4d483ca6298e9a_00e4f4bda8), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____vite_external_9aeb8d59b4d483ca6298e9a_a38878e1ee
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn____vite_external_9aeb8d59b4d483ca6298e9a_f8706b37b7(state)
            def clone():
                return value_8()
            return _Function(fn____vite_external_9aeb8d59b4d483ca6298e9a_f8706b37b7, invoke, clone, state._function_code(fn____vite_external_9aeb8d59b4d483ca6298e9a_f8706b37b7), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn____vite_external_9aeb8d59b4d483ca6298e9a_eb48069433(state)
            def clone():
                return value_10()
            return _Function(fn____vite_external_9aeb8d59b4d483ca6298e9a_eb48069433, invoke, clone, state._function_code(fn____vite_external_9aeb8d59b4d483ca6298e9a_eb48069433), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_5af987506d = False
def fn____vite_external_9aeb8d59b4d483ca6298e9a_5af987506d(state):
    "Generated function: fn____vite_external_9aeb8d59b4d483ca6298e9a_5af987506d"
    global _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_5af987506d, unit_fa6768f26563
    if not _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_5af987506d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_5af987506d = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "default", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_274415f941 = False
def fn____vite_external_9aeb8d59b4d483ca6298e9a_274415f941(state):
    "Generated function: fn____vite_external_9aeb8d59b4d483ca6298e9a_274415f941"
    global _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_274415f941, unit_fa6768f26563
    if not _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_274415f941:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____vite_external_9aeb8d59b4d483ca6298e9a_274415f941 = True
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

def fn____vite_external_9aeb8d59b4d483ca6298e9a_bd03631726(state) -> None:
    "Generated function: fn____vite_external_9aeb8d59b4d483ca6298e9a_bd03631726"
    try:
        value_1 = fn____vite_external_9aeb8d59b4d483ca6298e9a_4e04542128(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
