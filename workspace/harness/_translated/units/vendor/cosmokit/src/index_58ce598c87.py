# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_vendor_cosmokit_src_index_ts_t2p_module__e87b129a2e(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__e87b129a2e"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_index_ts_t2p_module__8d4285bc34 = False
def fn_vendor_cosmokit_src_index_ts_t2p_module__8d4285bc34(state):
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__8d4285bc34"
    global _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__8d4285bc34, unit_29f6652d3145, unit_5d9771473774, unit_6c5b35cf2654, unit_c29ca5dca329, unit_dbeee1d3e2c3, unit_e7971e324c9e
    if not _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__8d4285bc34:
        from harness._translated.units.vendor.cosmokit.src import array_0db72910a2 as unit_29f6652d3145
        from harness._translated.units.vendor.cosmokit.src import volatile_8d75acbcf9 as unit_5d9771473774
        from harness._translated.units.vendor.cosmokit.src import time_f0552954c7 as unit_6c5b35cf2654
        from harness._translated.units.vendor.cosmokit.src import string_f422c61a4a as unit_c29ca5dca329
        from harness._translated.units.vendor.cosmokit.src import misc_908289ddfb as unit_dbeee1d3e2c3
        from harness._translated.units.vendor.cosmokit.src import types_ca1fd5993e as unit_e7971e324c9e
        _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__8d4285bc34 = True
    try:
        value_1 = state.global_vendor_cosmokit_src_array_ts_t2p_module__2a183490bd
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global_vendor_cosmokit_src_types_ts_t2p_module__99ef1c9c91
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = _Cell(value_7)
        value_9 = state.global_vendor_cosmokit_src_time_ts_t2p_module_r_5de8b3c7ad
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = _Cell(value_9)
        value_11 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = _Cell(value_11)
        value_13 = _Vector([value_2, value_4, value_6, value_8, value_10, value_12], 6)
        local_t2p_l1_135d58562b_13 = _Cell(value_13)
        value_15 = local_t2p_l1_135d58562b_13
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_index_ts_t2p_module__ffa6fe02a7 = False
def fn_vendor_cosmokit_src_index_ts_t2p_module__ffa6fe02a7(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__ffa6fe02a7"
    global _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__ffa6fe02a7, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__ffa6fe02a7:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__ffa6fe02a7 = True
    try:
        value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_index_ts_t2p_module__9047829c97 = False
def fn_vendor_cosmokit_src_index_ts_t2p_module__9047829c97(state):
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__9047829c97"
    global _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__9047829c97, unit_5f1acd6a945c
    if not _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__9047829c97:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__9047829c97 = True
    try:
        def value_1():
            def invoke():
                return fn_vendor_cosmokit_src_index_ts_t2p_module__6b8f30b393(state)
            def clone():
                return value_1()
            return _Function(fn_vendor_cosmokit_src_index_ts_t2p_module__6b8f30b393, invoke, clone, state._function_code(fn_vendor_cosmokit_src_index_ts_t2p_module__6b8f30b393), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return fn_vendor_cosmokit_src_index_ts_t2p_module__42cb2f5122(state)
            def clone():
                return value_5()
            return _Function(fn_vendor_cosmokit_src_index_ts_t2p_module__42cb2f5122, invoke, clone, state._function_code(fn_vendor_cosmokit_src_index_ts_t2p_module__42cb2f5122), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return fn_vendor_cosmokit_src_index_ts_t2p_module__da4fbbb966(state)
            def clone():
                return value_9()
            return _Function(fn_vendor_cosmokit_src_index_ts_t2p_module__da4fbbb966, invoke, clone, state._function_code(fn_vendor_cosmokit_src_index_ts_t2p_module__da4fbbb966), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_10, True)
        value_12 = _Cell(value_11)
        def value_13():
            def invoke():
                return fn_vendor_cosmokit_src_index_ts_t2p_module__6fd753a8c7(state)
            def clone():
                return value_13()
            return _Function(fn_vendor_cosmokit_src_index_ts_t2p_module__6fd753a8c7, invoke, clone, state._function_code(fn_vendor_cosmokit_src_index_ts_t2p_module__6fd753a8c7), (state, ))
        value_14 = value_13()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_14, True)
        value_16 = _Cell(value_15)
        def value_17():
            def invoke():
                return fn_vendor_cosmokit_src_index_ts_t2p_module__b897ce67c2(state)
            def clone():
                return value_17()
            return _Function(fn_vendor_cosmokit_src_index_ts_t2p_module__b897ce67c2, invoke, clone, state._function_code(fn_vendor_cosmokit_src_index_ts_t2p_module__b897ce67c2), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_18, True)
        value_20 = _Cell(value_19)
        def value_21():
            def invoke():
                return fn_vendor_cosmokit_src_index_ts_t2p_module__f1be35c93d(state)
            def clone():
                return value_21()
            return _Function(fn_vendor_cosmokit_src_index_ts_t2p_module__f1be35c93d, invoke, clone, state._function_code(fn_vendor_cosmokit_src_index_ts_t2p_module__f1be35c93d), (state, ))
        value_22 = value_21()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleStarExp_dd0b2e1d67(state, value_22, True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_4, value_8, value_12, value_16, value_20, value_24], 6)
        local_t2p_l2_2f5406a576_25 = _Cell(value_25)
        value_27 = local_t2p_l2_2f5406a576_25
        return value_27
        return None
    except _Return as returned:
        return returned.value

def fn_vendor_cosmokit_src_index_ts_t2p_module__1e134fa8d8(state):
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__1e134fa8d8"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l3_4724bf89c3_1 = _Cell(value_1)
        value_3 = local_t2p_l3_4724bf89c3_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_index_ts_t2p_module__6b8f30b393 = False
def fn_vendor_cosmokit_src_index_ts_t2p_module__6b8f30b393(state):
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__6b8f30b393"
    global _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__6b8f30b393, unit_29f6652d3145
    if not _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__6b8f30b393:
        from harness._translated.units.vendor.cosmokit.src import array_0db72910a2 as unit_29f6652d3145
        _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__6b8f30b393 = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_array_ts_t2p_module__2a183490bd
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cosmokit_src_index_ts_t2p_module__42cb2f5122 = False
def fn_vendor_cosmokit_src_index_ts_t2p_module__42cb2f5122(state):
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__42cb2f5122"
    global _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__42cb2f5122, unit_e7971e324c9e
    if not _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__42cb2f5122:
        from harness._translated.units.vendor.cosmokit.src import types_ca1fd5993e as unit_e7971e324c9e
        _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__42cb2f5122 = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_types_ts_t2p_module__99ef1c9c91
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cosmokit_src_index_ts_t2p_module__da4fbbb966 = False
def fn_vendor_cosmokit_src_index_ts_t2p_module__da4fbbb966(state):
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__da4fbbb966"
    global _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__da4fbbb966, unit_dbeee1d3e2c3
    if not _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__da4fbbb966:
        from harness._translated.units.vendor.cosmokit.src import misc_908289ddfb as unit_dbeee1d3e2c3
        _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__da4fbbb966 = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_misc_ts_t2p_module_r_efaa747062
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cosmokit_src_index_ts_t2p_module__6fd753a8c7 = False
def fn_vendor_cosmokit_src_index_ts_t2p_module__6fd753a8c7(state):
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__6fd753a8c7"
    global _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__6fd753a8c7, unit_c29ca5dca329
    if not _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__6fd753a8c7:
        from harness._translated.units.vendor.cosmokit.src import string_f422c61a4a as unit_c29ca5dca329
        _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__6fd753a8c7 = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_string_ts_t2p_module_5d1488ccc7
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cosmokit_src_index_ts_t2p_module__b897ce67c2 = False
def fn_vendor_cosmokit_src_index_ts_t2p_module__b897ce67c2(state):
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__b897ce67c2"
    global _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__b897ce67c2, unit_6c5b35cf2654
    if not _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__b897ce67c2:
        from harness._translated.units.vendor.cosmokit.src import time_f0552954c7 as unit_6c5b35cf2654
        _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__b897ce67c2 = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_time_ts_t2p_module_r_5de8b3c7ad
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cosmokit_src_index_ts_t2p_module__f1be35c93d = False
def fn_vendor_cosmokit_src_index_ts_t2p_module__f1be35c93d(state):
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__f1be35c93d"
    global _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__f1be35c93d, unit_5d9771473774
    if not _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__f1be35c93d:
        from harness._translated.units.vendor.cosmokit.src import volatile_8d75acbcf9 as unit_5d9771473774
        _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__f1be35c93d = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_volatile_ts_t2p_modu_6bd70a4137
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn_vendor_cosmokit_src_index_ts_t2p_module__3171522f8e(state):
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__3171522f8e"
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cosmokit_src_index_ts__initializa_f6daa0e306 = False
def fn_vendor_cosmokit_src_index_ts__initializa_f6daa0e306(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_index_ts__initializa_f6daa0e306"
    global _linked_fn_vendor_cosmokit_src_index_ts__initializa_f6daa0e306, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_index_ts__initializa_f6daa0e306:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_index_ts__initializa_f6daa0e306 = True
    try:
        value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_vendor_cosmokit_src_index_ts_t2p_module__8d4285bc34(state)
            def clone():
                return value_2()
            return _Function(fn_vendor_cosmokit_src_index_ts_t2p_module__8d4285bc34, invoke, clone, state._function_code(fn_vendor_cosmokit_src_index_ts_t2p_module__8d4285bc34), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn_vendor_cosmokit_src_index_ts_t2p_module__e87b129a2e(state)
            def clone():
                return value_4()
            return _Function(fn_vendor_cosmokit_src_index_ts_t2p_module__e87b129a2e, invoke, clone, state._function_code(fn_vendor_cosmokit_src_index_ts_t2p_module__e87b129a2e), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn_vendor_cosmokit_src_index_ts_t2p_module__9047829c97(state)
            def clone():
                return value_8()
            return _Function(fn_vendor_cosmokit_src_index_ts_t2p_module__9047829c97, invoke, clone, state._function_code(fn_vendor_cosmokit_src_index_ts_t2p_module__9047829c97), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn_vendor_cosmokit_src_index_ts_t2p_module__1e134fa8d8(state)
            def clone():
                return value_10()
            return _Function(fn_vendor_cosmokit_src_index_ts_t2p_module__1e134fa8d8, invoke, clone, state._function_code(fn_vendor_cosmokit_src_index_ts_t2p_module__1e134fa8d8), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "vendor/cosmokit/src/index.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_index_ts_t2p_module__b3fc30ae06 = False
def fn_vendor_cosmokit_src_index_ts_t2p_module__b3fc30ae06(state):
    "Generated function: fn_vendor_cosmokit_src_index_ts_t2p_module__b3fc30ae06"
    global _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__b3fc30ae06, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__b3fc30ae06:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_index_ts_t2p_module__b3fc30ae06 = True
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

def fn_vendor_cosmokit_src_index_ts__initializa_53279feae0(state) -> None:
    "Generated function: fn_vendor_cosmokit_src_index_ts__initializa_53279feae0"
    try:
        value_1 = fn_vendor_cosmokit_src_index_ts__initializa_f6daa0e306(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
