# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_logger_ts_t2p_call_140_07e8afd2a3 = False
def fn_vendor_cordis_src_logger_ts_t2p_call_140_07e8afd2a3(state, local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2, local_t2p_l55_88de113ff7_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_call_140_07e8afd2a3"
    if not _by_value:
        local_t2p_l52_4223434bf1_0 = local_t2p_l52_4223434bf1_0._value if not local_t2p_l52_4223434bf1_0._state else local_t2p_l52_4223434bf1_0.get()
        local_t2p_l53_5fc9cb59f5_1 = local_t2p_l53_5fc9cb59f5_1._value if not local_t2p_l53_5fc9cb59f5_1._state else local_t2p_l53_5fc9cb59f5_1.get()
        local_t2p_l55_88de113ff7_3 = local_t2p_l55_88de113ff7_3._value if not local_t2p_l55_88de113ff7_3._state else local_t2p_l55_88de113ff7_3.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_call_140_07e8afd2a3, unit_51fda80c043a, unit_cf188636877f
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_call_140_07e8afd2a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_8 as unit_cf188636877f
        _linked_fn_vendor_cordis_src_logger_ts_t2p_call_140_07e8afd2a3 = True
    try:
        value_5 = local_t2p_l55_88de113ff7_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l52_4223434bf1_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l53_5fc9cb59f5_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l55_88de113ff7_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_fn_1400__6ecbeb1ed4(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_t2p_construc_45d81d05ea = False
def fn_vendor_cordis_src_logger_ts_t2p_construc_45d81d05ea(state, local_t2p_l388_6f31287587_0, local_t2p_l389_3da7494dc8_1, local_t2p_l390_a7b6cdc305_2, local_t2p_l391_0a6d4143c5_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_logger_ts_t2p_construc_45d81d05ea"
    if not _by_value:
        local_t2p_l388_6f31287587_0 = local_t2p_l388_6f31287587_0._value if not local_t2p_l388_6f31287587_0._state else local_t2p_l388_6f31287587_0.get()
        local_t2p_l389_3da7494dc8_1 = local_t2p_l389_3da7494dc8_1._value if not local_t2p_l389_3da7494dc8_1._state else local_t2p_l389_3da7494dc8_1.get()
        local_t2p_l390_a7b6cdc305_2 = local_t2p_l390_a7b6cdc305_2._value if not local_t2p_l390_a7b6cdc305_2._state else local_t2p_l390_a7b6cdc305_2.get()
        local_t2p_l391_0a6d4143c5_3 = local_t2p_l391_0a6d4143c5_3._value if not local_t2p_l391_0a6d4143c5_3._state else local_t2p_l391_0a6d4143c5_3.get()
    global _linked_fn_vendor_cordis_src_logger_ts_t2p_construc_45d81d05ea, unit_51fda80c043a, unit_cf188636877f
    if not _linked_fn_vendor_cordis_src_logger_ts_t2p_construc_45d81d05ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.logger_b7ebe7944b.functions import part_8 as unit_cf188636877f
        _linked_fn_vendor_cordis_src_logger_ts_t2p_construc_45d81d05ea = True
    try:
        value_5 = local_t2p_l388_6f31287587_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l389_3da7494dc8_1
        value_8 = local_t2p_l390_a7b6cdc305_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 0.0, True)
        value_10 = local_t2p_l390_a7b6cdc305_2
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 1.0, True)
        value_12 = local_t2p_l391_0a6d4143c5_3
        value_13 = _Cell(value_12)
        value_14 = unit_cf188636877f.fn_vendor_cordis_src_logger_ts_t2p_ctor_252_cdc4921010(state, value_6, value_7, value_9, value_11, value_13, True)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_Logger_2532__0e946a47d7 = False
def fn_vendor_cordis_src_logger_ts_Logger_2532__0e946a47d7(state):
    "Generated function: fn_vendor_cordis_src_logger_ts_Logger_2532__0e946a47d7"
    global _linked_fn_vendor_cordis_src_logger_ts_Logger_2532__0e946a47d7, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_logger_ts_Logger_2532__0e946a47d7:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_logger_ts_Logger_2532__0e946a47d7 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Logger", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_c16_5572___i_b3a64a5eed = False
def fn_vendor_cordis_src_logger_ts_c16_5572___i_b3a64a5eed(state):
    "Generated function: fn_vendor_cordis_src_logger_ts_c16_5572___i_b3a64a5eed"
    global _linked_fn_vendor_cordis_src_logger_ts_c16_5572___i_b3a64a5eed, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_logger_ts_c16_5572___i_b3a64a5eed:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_logger_ts_c16_5572___i_b3a64a5eed = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "c16", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_logger_ts_c256_5679____8628a1205b = False
def fn_vendor_cordis_src_logger_ts_c256_5679____8628a1205b(state):
    "Generated function: fn_vendor_cordis_src_logger_ts_c256_5679____8628a1205b"
    global _linked_fn_vendor_cordis_src_logger_ts_c256_5679____8628a1205b, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_logger_ts_c256_5679____8628a1205b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_logger_ts_c256_5679____8628a1205b = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "c256", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
