# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_4dfa6c08fa = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_4dfa6c08fa(state, local_t2p_l159_6525af1b89_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_4dfa6c08fa"
    if not _by_value:
        local_t2p_l159_6525af1b89_0 = local_t2p_l159_6525af1b89_0._value if not local_t2p_l159_6525af1b89_0._state else local_t2p_l159_6525af1b89_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_4dfa6c08fa, unit_7dcb9486d749, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_4dfa6c08fa:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_0 as unit_7dcb9486d749
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_4dfa6c08fa = True
    try:
        value_2 = local_t2p_l159_6525af1b89_0
        value_3 = local_t2p_l159_6525af1b89_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "@t2:async:1860:1875:parameterInput", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l159_6525af1b89_0
        def value_7():
            def invoke(argument0):
                return unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_1_b49db04c4f(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_1_b49db04c4f, invoke, clone, state._function_code(unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_t2p_async_1_b49db04c4f), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_4e19587658 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_4e19587658(state, local_t2p_l170_ee05324780_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_4e19587658"
    if not _by_value:
        local_t2p_l170_ee05324780_0 = local_t2p_l170_ee05324780_0._value if not local_t2p_l170_ee05324780_0._state else local_t2p_l170_ee05324780_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_4e19587658, unit_a28d0c353178, unit_fabee925a72d
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_4e19587658:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_7 as unit_fabee925a72d
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_4e19587658 = True
    try:
        value_2 = local_t2p_l170_ee05324780_0
        value_3 = local_t2p_l170_ee05324780_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        def value_5():
            def invoke(argument0):
                return unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_async_2_405b2f281e(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_async_2_405b2f281e, invoke, clone, state._function_code(unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_async_2_405b2f281e), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_2, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_aece28f8c8 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_aece28f8c8(state, local_t2p_l201_6cec617665_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_aece28f8c8"
    if not _by_value:
        local_t2p_l201_6cec617665_0 = local_t2p_l201_6cec617665_0._value if not local_t2p_l201_6cec617665_0._state else local_t2p_l201_6cec617665_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_aece28f8c8, unit_09df672743ae, unit_8cb2786f2d0d, unit_a28d0c353178, unit_de618a50001c
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_aece28f8c8:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_d as unit_09df672743ae
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_a as unit_8cb2786f2d0d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_aece28f8c8 = True
    try:
        value_2 = local_t2p_l201_6cec617665_0
        value_3 = local_t2p_l201_6cec617665_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_2, "@t2:async:2904:2919:arrayPattern", value_5, True)
        value_7 = local_t2p_l201_6cec617665_0
        def value_8():
            def invoke(argument0):
                return unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_async_2_30d780fee1(state, _Cell(argument0))
            def clone():
                return value_8()
            return _Function(unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_async_2_30d780fee1, invoke, clone, state._function_code(unit_8cb2786f2d0d.fn_vendor_loader_src_resolve_ts_t2p_async_2_30d780fee1), (state, ))
        value_9 = value_8()
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushFinally_20355_6e2fc1502b(state, value_7, value_9, True)
        value_11 = local_t2p_l201_6cec617665_0
        def value_12():
            def invoke(argument0):
                return unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_2_7a098f6713(state, _Cell(argument0))
            def clone():
                return value_12()
            return _Function(unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_2_7a098f6713, invoke, clone, state._function_code(unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_2_7a098f6713), (state, ))
        value_13 = value_12()
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b7692412b6 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_b7692412b6(state, local_t2p_l211_804722c2e7_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_b7692412b6"
    if not _by_value:
        local_t2p_l211_804722c2e7_0 = local_t2p_l211_804722c2e7_0._value if not local_t2p_l211_804722c2e7_0._state else local_t2p_l211_804722c2e7_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b7692412b6, unit_09df672743ae, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b7692412b6:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_d as unit_09df672743ae
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_b7692412b6 = True
    try:
        value_2 = local_t2p_l211_804722c2e7_0
        value_3 = local_t2p_l211_804722c2e7_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        def value_5():
            def invoke(argument0):
                return unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_2_36099f4c4c(state, _Cell(argument0))
            def clone():
                return value_5()
            return _Function(unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_2_36099f4c4c, invoke, clone, state._function_code(unit_09df672743ae.fn_vendor_loader_src_resolve_ts_t2p_async_2_36099f4c4c), (state, ))
        value_6 = value_5()
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_2, value_4, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_export__0fe9802319 = False
def fn_vendor_loader_src_resolve_ts_t2p_export__0fe9802319(state):
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_export__0fe9802319"
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_export__0fe9802319, unit_232313f05355, unit_c6d0a8d45985
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_export__0fe9802319:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_f as unit_c6d0a8d45985
        _linked_fn_vendor_loader_src_resolve_ts_t2p_export__0fe9802319 = True
    try:
        def value_1():
            def invoke(argument0, argument1):
                return unit_c6d0a8d45985.fn_vendor_loader_src_resolve_ts_createResol_0302d2b2b1(state, _Cell(argument0), _Cell(argument1))
            def clone():
                return value_1()
            return _Function(unit_c6d0a8d45985.fn_vendor_loader_src_resolve_ts_createResol_0302d2b2b1, invoke, clone, state._function_code(unit_c6d0a8d45985.fn_vendor_loader_src_resolve_ts_createResol_0302d2b2b1), (state, ))
        value_2 = value_1()
        value_3 = unit_232313f05355.fn_t2p_rt_core_ts_jsModuleAsyncFunction_723_586993a5d2(state, "vendor_loader_src_resolve_ts:3590", "createResolve", 1.0, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
