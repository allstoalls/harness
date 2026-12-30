# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715 = False
def fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715(state):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715, unit_5b13a77dc822
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_948a50a715 = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_1de58a9fa8 = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_1de58a9fa8(state, local_t2p_l247_8ba40fafca_0, local_t2p_l248_babe08786a_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_1de58a9fa8"
    if not _by_value:
        local_t2p_l247_8ba40fafca_0 = local_t2p_l247_8ba40fafca_0._value if not local_t2p_l247_8ba40fafca_0._state else local_t2p_l247_8ba40fafca_0.get()
        local_t2p_l248_babe08786a_1 = local_t2p_l248_babe08786a_1._value if not local_t2p_l248_babe08786a_1._state else local_t2p_l248_babe08786a_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_1de58a9fa8, unit_2ae09099f07c, unit_a28d0c353178, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_1de58a9fa8:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_4 as unit_2ae09099f07c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_1de58a9fa8 = True
    try:
        value_3 = local_t2p_l248_babe08786a_1
        value_4 = local_t2p_l248_babe08786a_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:9513:9535:arrayPattern", True)
        value_6 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_5, 0.0, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6, True)
        value_8 = local_t2p_l248_babe08786a_1
        value_9 = local_t2p_l247_8ba40fafca_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_async_94_f16e851034(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_async_94_f16e851034, invoke, clone, state._function_code(unit_2ae09099f07c.fn_vendor_cordis_src_events_ts_t2p_async_94_f16e851034), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_77b6ddd060 = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_77b6ddd060(state, local_t2p_l265_b22032509d_0, local_t2p_l266_fee92970db_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_77b6ddd060"
    if not _by_value:
        local_t2p_l265_b22032509d_0 = local_t2p_l265_b22032509d_0._value if not local_t2p_l265_b22032509d_0._state else local_t2p_l265_b22032509d_0.get()
        local_t2p_l266_fee92970db_1 = local_t2p_l266_fee92970db_1._value if not local_t2p_l266_fee92970db_1._state else local_t2p_l266_fee92970db_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_77b6ddd060, unit_97e3fc1394c8, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_77b6ddd060:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_5 as unit_97e3fc1394c8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_77b6ddd060 = True
    try:
        value_3 = local_t2p_l266_fee92970db_1
        value_4 = local_t2p_l266_fee92970db_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:9485:9499:parameterInput", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l266_fee92970db_1
        value_8 = local_t2p_l265_b22032509d_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_async_94_96839a75eb(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_async_94_96839a75eb, invoke, clone, state._function_code(unit_97e3fc1394c8.fn_vendor_cordis_src_events_ts_t2p_async_94_96839a75eb), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_103_f6b5ca741b = False
def fn_vendor_cordis_src_events_ts_t2p_call_103_f6b5ca741b(state, local_t2p_l338_73e917c1d2_0, local_t2p_l339_697156627f_1, local_t2p_l340_8671252379_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_103_f6b5ca741b"
    if not _by_value:
        local_t2p_l338_73e917c1d2_0 = local_t2p_l338_73e917c1d2_0._value if not local_t2p_l338_73e917c1d2_0._state else local_t2p_l338_73e917c1d2_0.get()
        local_t2p_l339_697156627f_1 = local_t2p_l339_697156627f_1._value if not local_t2p_l339_697156627f_1._state else local_t2p_l339_697156627f_1.get()
        local_t2p_l340_8671252379_2 = local_t2p_l340_8671252379_2._value if not local_t2p_l340_8671252379_2._state else local_t2p_l340_8671252379_2.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_103_f6b5ca741b, unit_51fda80c043a, unit_98b689c1db8d
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_103_f6b5ca741b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_3 as unit_98b689c1db8d
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_103_f6b5ca741b = True
    try:
        value_4 = local_t2p_l338_73e917c1d2_0
        value_5 = local_t2p_l339_697156627f_1
        value_6 = local_t2p_l340_8671252379_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6(state, value_6, 0.0, True)
        value_8 = unit_98b689c1db8d.fn_vendor_cordis_src_events_ts_t2p_method_1_3ae114f4e6(state, value_4, value_5, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_1f660720ea = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_1f660720ea(state, local_t2p_l354_3cc7795cc5_0, local_t2p_l355_f589554cb5_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_1f660720ea"
    if not _by_value:
        local_t2p_l354_3cc7795cc5_0 = local_t2p_l354_3cc7795cc5_0._value if not local_t2p_l354_3cc7795cc5_0._state else local_t2p_l354_3cc7795cc5_0.get()
        local_t2p_l355_f589554cb5_1 = local_t2p_l355_f589554cb5_1._value if not local_t2p_l355_f589554cb5_1._state else local_t2p_l355_f589554cb5_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_1f660720ea, unit_a28d0c353178, unit_d52fb743b474
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_1f660720ea:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_7 as unit_d52fb743b474
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_1f660720ea = True
    try:
        value_3 = local_t2p_l355_f589554cb5_1
        value_4 = local_t2p_l355_f589554cb5_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l354_3cc7795cc5_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_async_11_e814fc0734(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_async_11_e814fc0734, invoke, clone, state._function_code(unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_async_11_e814fc0734), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_11_513b1ce7f0 = False
def fn_vendor_cordis_src_events_ts_t2p_async_11_513b1ce7f0(state, local_t2p_l368_362cc58a57_0, local_t2p_l369_94f30f14f9_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_11_513b1ce7f0"
    if not _by_value:
        local_t2p_l368_362cc58a57_0 = local_t2p_l368_362cc58a57_0._value if not local_t2p_l368_362cc58a57_0._state else local_t2p_l368_362cc58a57_0.get()
        local_t2p_l369_94f30f14f9_1 = local_t2p_l369_94f30f14f9_1._value if not local_t2p_l369_94f30f14f9_1._state else local_t2p_l369_94f30f14f9_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_513b1ce7f0, unit_a28d0c353178, unit_ae8ac099c20e
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_513b1ce7f0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_8 as unit_ae8ac099c20e
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_11_513b1ce7f0 = True
    try:
        value_3 = local_t2p_l369_94f30f14f9_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "result_11183", "result", False, True)
        value_5 = local_t2p_l369_94f30f14f9_1
        value_6 = local_t2p_l368_362cc58a57_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_async_11_22294057eb(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_async_11_22294057eb, invoke, clone, state._function_code(unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_async_11_22294057eb), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_739_9b5c366075 = False
def fn_vendor_cordis_src_events_ts_t2p_call_739_9b5c366075(state, local_t2p_l804_35ac0914a3_0, local_t2p_l805_7b21692dbc_1, local_t2p_l806_16615175a1_2, local_t2p_l807_11a7516021_3, local_t2p_l808_fcfd6368a8_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_739_9b5c366075"
    if not _by_value:
        local_t2p_l804_35ac0914a3_0 = local_t2p_l804_35ac0914a3_0._value if not local_t2p_l804_35ac0914a3_0._state else local_t2p_l804_35ac0914a3_0.get()
        local_t2p_l805_7b21692dbc_1 = local_t2p_l805_7b21692dbc_1._value if not local_t2p_l805_7b21692dbc_1._state else local_t2p_l805_7b21692dbc_1.get()
        local_t2p_l806_16615175a1_2 = local_t2p_l806_16615175a1_2._value if not local_t2p_l806_16615175a1_2._state else local_t2p_l806_16615175a1_2.get()
        local_t2p_l807_11a7516021_3 = local_t2p_l807_11a7516021_3._value if not local_t2p_l807_11a7516021_3._state else local_t2p_l807_11a7516021_3.get()
        local_t2p_l808_fcfd6368a8_4 = local_t2p_l808_fcfd6368a8_4._value if not local_t2p_l808_fcfd6368a8_4._state else local_t2p_l808_fcfd6368a8_4.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_739_9b5c366075, unit_51fda80c043a, unit_d52fb743b474
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_739_9b5c366075:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_7 as unit_d52fb743b474
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_739_9b5c366075 = True
    try:
        value_6 = local_t2p_l804_35ac0914a3_0
        value_7 = local_t2p_l808_fcfd6368a8_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l805_7b21692dbc_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l806_16615175a1_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l807_11a7516021_3
        value_14 = local_t2p_l808_fcfd6368a8_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = local_t2p_l808_fcfd6368a8_4
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 1.0, True)
        value_18 = unit_d52fb743b474.fn_vendor_cordis_src_events_ts_t2p_fn_7394__8c643ee1b3(state, value_6, value_8, value_10, value_12, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value
