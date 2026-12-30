# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_logger_ts_t2p_call_155_e223d8b78b = False
def fn_vendor_cordis_src_logger_ts_t2p_call_155_e223d8b78b(state, local_t2p_l98_fb80d8a83a_0, local_t2p_l99_92f082e013_1, local_t2p_l100_b145b592de_2, local_t2p_l101_11840e347f_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_155_e223d8b78b"
    if not _by_value:
        local_t2p_l98_fb80d8a83a_0 = local_t2p_l98_fb80d8a83a_0._value if not local_t2p_l98_fb80d8a83a_0._state else local_t2p_l98_fb80d8a83a_0.get()
        local_t2p_l99_92f082e013_1 = local_t2p_l99_92f082e013_1._value if not local_t2p_l99_92f082e013_1._state else local_t2p_l99_92f082e013_1.get()
        local_t2p_l101_11840e347f_3 = local_t2p_l101_11840e347f_3._value if not local_t2p_l101_11840e347f_3._state else local_t2p_l101_11840e347f_3.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_155_e223d8b78b, unit_51fda80c043a, unit_f304cd9df45a
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_155_e223d8b78b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_5 as unit_f304cd9df45a
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_155_e223d8b78b = True
    try:
        value_5 = local_t2p_l101_11840e347f_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l98_fb80d8a83a_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l99_92f082e013_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l101_11840e347f_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_f304cd9df45a.fn_vendor_cordis_src_logger_ts_t2p_fn_1556__66a024cdab(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_LoggerServic_c5eb15f816 = False
def fn_vendor_cordis_src_logger_ts_LoggerServic_c5eb15f816(state):
    "Generated function: fn_vendor_cordis_src_logger_ts_LoggerServic_c5eb15f816"
    global _linked_fn_vendor_cordis_src_logger_ts_LoggerServic_c5eb15f816, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_logger_ts_LoggerServic_c5eb15f816:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_logger_ts_LoggerServic_c5eb15f816 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "LoggerService", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
