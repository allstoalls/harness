# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1369__46228e7b5d = False
def fn_vendor_cordis_src_logger_ts_t2p_fn_1369__46228e7b5d(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, local_t2p_l36_817f2a98e4_2, local_t2p_l37_91a9f6584d_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_fn_1369__46228e7b5d"
    if not _by_value:
        local_t2p_l37_91a9f6584d_3 = local_t2p_l37_91a9f6584d_3._value if not local_t2p_l37_91a9f6584d_3._state else local_t2p_l37_91a9f6584d_3.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1369__46228e7b5d, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1369__46228e7b5d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_logger_ts_t2p_fn_1369__46228e7b5d = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "String", True, True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = local_t2p_l37_91a9f6584d_3
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_8], 1)
        local_t2p_l38_1ba6fabe56_9 = _Cell(value_9)
        value_11 = local_t2p_l38_1ba6fabe56_9
        value_12 = value_11
        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_12, "String", True, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_call_144_5ce350de47 = False
def fn_vendor_cordis_src_logger_ts_t2p_call_144_5ce350de47(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, local_t2p_l67_c324e1f797_2, local_t2p_l68_7c1e8a52bd_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_144_5ce350de47"
    if not _by_value:
        local_t2p_l65_f9c133897b_0 = local_t2p_l65_f9c133897b_0._value if not local_t2p_l65_f9c133897b_0._state else local_t2p_l65_f9c133897b_0.get()
        local_t2p_l66_5e235f308e_1 = local_t2p_l66_5e235f308e_1._value if not local_t2p_l66_5e235f308e_1._state else local_t2p_l66_5e235f308e_1.get()
        local_t2p_l68_7c1e8a52bd_3 = local_t2p_l68_7c1e8a52bd_3._value if not local_t2p_l68_7c1e8a52bd_3._state else local_t2p_l68_7c1e8a52bd_3.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_144_5ce350de47, unit_51fda80c043a, unit_ebcdcb486816
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_144_5ce350de47:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_2 as unit_ebcdcb486816
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_144_5ce350de47 = True
    try:
        value_5 = local_t2p_l68_7c1e8a52bd_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l65_f9c133897b_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l66_5e235f308e_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l68_7c1e8a52bd_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_ebcdcb486816.fn_vendor_cordis_src_logger_ts_t2p_fn_1443__f28eb8dfc1(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value
