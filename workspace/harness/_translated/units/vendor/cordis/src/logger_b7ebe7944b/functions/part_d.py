# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_logger_ts_t2p_call_148_6ef5603845 = False
def fn_vendor_cordis_src_logger_ts_t2p_call_148_6ef5603845(state, local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, local_t2p_l76_7abea40ec6_2, local_t2p_l77_93acd82ba8_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_148_6ef5603845"
    if not _by_value:
        local_t2p_l74_dfd2936577_0 = local_t2p_l74_dfd2936577_0._value if not local_t2p_l74_dfd2936577_0._state else local_t2p_l74_dfd2936577_0.get()
        local_t2p_l75_8904cfc5f1_1 = local_t2p_l75_8904cfc5f1_1._value if not local_t2p_l75_8904cfc5f1_1._state else local_t2p_l75_8904cfc5f1_1.get()
        local_t2p_l77_93acd82ba8_3 = local_t2p_l77_93acd82ba8_3._value if not local_t2p_l77_93acd82ba8_3._state else local_t2p_l77_93acd82ba8_3.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_148_6ef5603845, unit_51fda80c043a, unit_c54183645c97
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_148_6ef5603845:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_3 as unit_c54183645c97
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_148_6ef5603845 = True
    try:
        value_5 = local_t2p_l77_93acd82ba8_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l74_dfd2936577_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l75_8904cfc5f1_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l77_93acd82ba8_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_c54183645c97.fn_vendor_cordis_src_logger_ts_t2p_fn_1486__341750f080(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value
