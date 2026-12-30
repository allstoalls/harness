# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_54_df583006ca = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_54_df583006ca(state, local_t2p_l530_ba9203539e_0, local_t2p_l531_fc838e851f_1, local_t2p_l532_691e756ac2_2, local_t2p_l533_ecda6dd5e5_3, local_t2p_l534_4bfc2a95c8_4, local_t2p_l535_ce7ac7303c_5, local_t2p_l536_9efe786c56_6, _by_value=False):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_54_df583006ca"
    if not _by_value:
        local_t2p_l530_ba9203539e_0 = local_t2p_l530_ba9203539e_0._value if not local_t2p_l530_ba9203539e_0._state else local_t2p_l530_ba9203539e_0.get()
        local_t2p_l531_fc838e851f_1 = local_t2p_l531_fc838e851f_1._value if not local_t2p_l531_fc838e851f_1._state else local_t2p_l531_fc838e851f_1.get()
        local_t2p_l532_691e756ac2_2 = local_t2p_l532_691e756ac2_2._value if not local_t2p_l532_691e756ac2_2._state else local_t2p_l532_691e756ac2_2.get()
        local_t2p_l533_ecda6dd5e5_3 = local_t2p_l533_ecda6dd5e5_3._value if not local_t2p_l533_ecda6dd5e5_3._state else local_t2p_l533_ecda6dd5e5_3.get()
        local_t2p_l534_4bfc2a95c8_4 = local_t2p_l534_4bfc2a95c8_4._value if not local_t2p_l534_4bfc2a95c8_4._state else local_t2p_l534_4bfc2a95c8_4.get()
        local_t2p_l535_ce7ac7303c_5 = local_t2p_l535_ce7ac7303c_5._value if not local_t2p_l535_ce7ac7303c_5._state else local_t2p_l535_ce7ac7303c_5.get()
        local_t2p_l536_9efe786c56_6 = local_t2p_l536_9efe786c56_6._value if not local_t2p_l536_9efe786c56_6._state else local_t2p_l536_9efe786c56_6.get()
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_54_df583006ca, unit_51791948b70b, unit_51fda80c043a
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_54_df583006ca:
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_b as unit_51791948b70b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_54_df583006ca = True
    try:
        value_8 = local_t2p_l530_ba9203539e_0
        value_9 = local_t2p_l531_fc838e851f_1
        value_10 = local_t2p_l532_691e756ac2_2
        value_11 = local_t2p_l536_9efe786c56_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l533_ecda6dd5e5_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l534_4bfc2a95c8_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l535_ce7ac7303c_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l536_9efe786c56_6
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = local_t2p_l536_9efe786c56_6
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 1.0, True)
        value_23 = unit_51791948b70b.fn_vendor_cosmokit_src_types_ts_t2p_fn_5409_2d287c041b(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, value_20, value_22, True)
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_export__053aeb08a6 = False
def fn_vendor_cosmokit_src_types_ts_t2p_export__053aeb08a6(state):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_export__053aeb08a6"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__053aeb08a6, unit_e7971e324c9e
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__053aeb08a6:
        from harness._translated.units.vendor.cosmokit.src import types_ca1fd5993e as unit_e7971e324c9e
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_export__053aeb08a6 = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_types_ts_hexToArrayB_0a8fb61ef6
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
