# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_d04d676bc7 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_1_d04d676bc7(state, local_t2p_l101_11840e347f_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_1_d04d676bc7"
    if not _by_value:
        local_t2p_l101_11840e347f_0 = local_t2p_l101_11840e347f_0._value if not local_t2p_l101_11840e347f_0._state else local_t2p_l101_11840e347f_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_d04d676bc7, unit_1353e05fb7b6, unit_a28d0c353178, unit_a3f5c78ce292, unit_fabee925a72d
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_d04d676bc7:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_e as unit_1353e05fb7b6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_7 as unit_fabee925a72d
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_1_d04d676bc7 = True
    try:
        value_2 = local_t2p_l101_11840e347f_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_2, True)
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_3, True)
        if value_4:
            value_5 = local_t2p_l101_11840e347f_0
            def value_6():
                def invoke(argument0):
                    return unit_1353e05fb7b6.fn_vendor_loader_src_resolve_ts_t2p_async_1_a3a815adc2(state, _Cell(argument0))
                def clone():
                    return value_6()
                return _Function(unit_1353e05fb7b6.fn_vendor_loader_src_resolve_ts_t2p_async_1_a3a815adc2, invoke, clone, state._function_code(unit_1353e05fb7b6.fn_vendor_loader_src_resolve_ts_t2p_async_1_a3a815adc2), (state, ))
            value_7 = value_6()
            value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_7, True)
        else:
            value_9 = local_t2p_l101_11840e347f_0
            def value_10():
                def invoke(argument0):
                    return unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_async_1_f6cd31442d(state, _Cell(argument0))
                def clone():
                    return value_10()
                return _Function(unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_async_1_f6cd31442d, invoke, clone, state._function_code(unit_fabee925a72d.fn_vendor_loader_src_resolve_ts_t2p_async_1_f6cd31442d), (state, ))
            value_11 = value_10()
            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_call_ve_773a9d22f4 = False
def fn_vendor_loader_src_resolve_ts_t2p_call_ve_773a9d22f4(state, local_t2p_l102_cfdbf1cea5_0, local_t2p_l103_c6600a5705_1, local_t2p_l104_7e36effbcb_2, local_t2p_l105_94afa48e74_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_call_ve_773a9d22f4"
    if not _by_value:
        local_t2p_l102_cfdbf1cea5_0 = local_t2p_l102_cfdbf1cea5_0._value if not local_t2p_l102_cfdbf1cea5_0._state else local_t2p_l102_cfdbf1cea5_0.get()
        local_t2p_l103_c6600a5705_1 = local_t2p_l103_c6600a5705_1._value if not local_t2p_l103_c6600a5705_1._state else local_t2p_l103_c6600a5705_1.get()
        local_t2p_l105_94afa48e74_3 = local_t2p_l105_94afa48e74_3._value if not local_t2p_l105_94afa48e74_3._state else local_t2p_l105_94afa48e74_3.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_call_ve_773a9d22f4, unit_51fda80c043a, unit_7dcb9486d749
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_call_ve_773a9d22f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_0 as unit_7dcb9486d749
        _linked_fn_vendor_loader_src_resolve_ts_t2p_call_ve_773a9d22f4 = True
    try:
        value_5 = local_t2p_l103_c6600a5705_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l105_94afa48e74_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l102_cfdbf1cea5_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l105_94afa48e74_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_7dcb9486d749.fn_vendor_loader_src_resolve_ts_isTransient_7ac3efff8b(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_660bda3571 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_3_660bda3571(state, local_t2p_l232_30d45adcf1_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_3_660bda3571"
    if not _by_value:
        local_t2p_l232_30d45adcf1_0 = local_t2p_l232_30d45adcf1_0._value if not local_t2p_l232_30d45adcf1_0._state else local_t2p_l232_30d45adcf1_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_660bda3571, unit_18fc1bd940ca, unit_46acd96066bc, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_660bda3571:
        from harness._translated.units.vendor.loader.src import resolve_f377b9ae8f as unit_18fc1bd940ca
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_9 as unit_46acd96066bc
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_660bda3571 = True
    try:
        value_2 = state.global_vendor_loader_src_resolve_ts_cache_868___12981c984a
        value_2 = value_2._value if not value_2._state else value_2.get()
        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_2, "cache", True)
        value_4 = local_t2p_l232_30d45adcf1_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "scope_3643", True)
        value_6 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_3, value_5, True, True)
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_7,))
        value_9 = local_t2p_l232_30d45adcf1_0
        def value_10():
            def invoke(argument0):
                return unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_3_5ef588bbdf(state, _Cell(argument0))
            def clone():
                return value_10()
            return _Function(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_3_5ef588bbdf, invoke, clone, state._function_code(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_3_5ef588bbdf), (state, ))
        value_11 = value_10()
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_514dc39ec4 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_3_514dc39ec4(state, local_t2p_l234_99f8724dff_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_3_514dc39ec4"
    if not _by_value:
        local_t2p_l234_99f8724dff_0 = local_t2p_l234_99f8724dff_0._value if not local_t2p_l234_99f8724dff_0._state else local_t2p_l234_99f8724dff_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_514dc39ec4, unit_46acd96066bc, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_514dc39ec4:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_9 as unit_46acd96066bc
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_3_514dc39ec4 = True
    try:
        value_2 = local_t2p_l234_99f8724dff_0
        value_3 = local_t2p_l234_99f8724dff_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "resolve_3702", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        value_6 = not (value_5)
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_7,))
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_8, True)
        value_10 = local_t2p_l234_99f8724dff_0
        def value_11():
            def invoke(argument0):
                return unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_3_2778b8efb4(state, _Cell(argument0))
            def clone():
                return value_11()
            return _Function(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_3_2778b8efb4, invoke, clone, state._function_code(unit_46acd96066bc.fn_vendor_loader_src_resolve_ts_t2p_async_3_2778b8efb4), (state, ))
        value_12 = value_11()
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_12, True)
        return None
    except _Return as returned:
        return returned.value
