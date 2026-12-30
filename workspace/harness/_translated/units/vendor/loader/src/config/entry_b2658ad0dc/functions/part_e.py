# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_477400119c = False
def fn_vendor_loader_src_config_entry_ts_t2p_mo_477400119c(state):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_mo_477400119c"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_477400119c, unit_5f1acd6a945c, unit_74c57addc6ff, unit_d7b471c6ca99
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_477400119c:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config import entry_b2658ad0dc as unit_74c57addc6ff
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_0 as unit_d7b471c6ca99
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_477400119c = True
    try:
        value_1 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_ex_cc0390d649(state)
            def clone():
                return value_2()
            return _Function(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_ex_cc0390d649, invoke, clone, state._function_code(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_ex_cc0390d649), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "Entry", value_1, "Entry_1686", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_5], 1)
        local_t2p_l63_db453540ac_6 = _Cell(value_6)
        value_8 = local_t2p_l63_db453540ac_6
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_c3858c96d9 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_c3858c96d9(state, local_t2p_l442_981916214f_0, local_t2p_l443_7cdff1acde_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_c3858c96d9"
    if not _by_value:
        local_t2p_l442_981916214f_0 = local_t2p_l442_981916214f_0._value if not local_t2p_l442_981916214f_0._state else local_t2p_l442_981916214f_0.get()
        local_t2p_l443_7cdff1acde_1 = local_t2p_l443_7cdff1acde_1._value if not local_t2p_l443_7cdff1acde_1._state else local_t2p_l443_7cdff1acde_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_c3858c96d9, unit_5286cd2fb179, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_c3858c96d9:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_a as unit_5286cd2fb179
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_c3858c96d9 = True
    try:
        value_3 = local_t2p_l443_7cdff1acde_1
        value_4 = local_t2p_l442_981916214f_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_ff0ea00fd4(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_ff0ea00fd4, invoke, clone, state._function_code(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_ff0ea00fd4), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_5b541fa2de = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_5b541fa2de(state, local_t2p_l529_e1ecbfe862_0, local_t2p_l530_ba9203539e_1, local_t2p_l531_fc838e851f_2, local_t2p_l532_691e756ac2_3, local_t2p_l533_ecda6dd5e5_4, local_t2p_l534_4bfc2a95c8_5, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_5b541fa2de"
    if not _by_value:
        local_t2p_l529_e1ecbfe862_0 = local_t2p_l529_e1ecbfe862_0._value if not local_t2p_l529_e1ecbfe862_0._state else local_t2p_l529_e1ecbfe862_0.get()
        local_t2p_l530_ba9203539e_1 = local_t2p_l530_ba9203539e_1._value if not local_t2p_l530_ba9203539e_1._state else local_t2p_l530_ba9203539e_1.get()
        local_t2p_l531_fc838e851f_2 = local_t2p_l531_fc838e851f_2._value if not local_t2p_l531_fc838e851f_2._state else local_t2p_l531_fc838e851f_2.get()
        local_t2p_l532_691e756ac2_3 = local_t2p_l532_691e756ac2_3._value if not local_t2p_l532_691e756ac2_3._state else local_t2p_l532_691e756ac2_3.get()
        local_t2p_l534_4bfc2a95c8_5 = local_t2p_l534_4bfc2a95c8_5._value if not local_t2p_l534_4bfc2a95c8_5._state else local_t2p_l534_4bfc2a95c8_5.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_5b541fa2de, unit_40369aa6799f, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_5b541fa2de:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_f as unit_40369aa6799f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_5b541fa2de = True
    try:
        value_7 = local_t2p_l529_e1ecbfe862_0
        value_8 = local_t2p_l530_ba9203539e_1
        value_9 = local_t2p_l534_4bfc2a95c8_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l531_fc838e851f_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l532_691e756ac2_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l534_4bfc2a95c8_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_fn_564bd19bbe(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_bee58d4ecc = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_bee58d4ecc(state, local_t2p_l595_702cd2a90c_0, local_t2p_l596_a29b823e1a_1, local_t2p_l597_1c17ea01e4_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_bee58d4ecc"
    if not _by_value:
        local_t2p_l595_702cd2a90c_0 = local_t2p_l595_702cd2a90c_0._value if not local_t2p_l595_702cd2a90c_0._state else local_t2p_l595_702cd2a90c_0.get()
        local_t2p_l596_a29b823e1a_1 = local_t2p_l596_a29b823e1a_1._value if not local_t2p_l596_a29b823e1a_1._state else local_t2p_l596_a29b823e1a_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_bee58d4ecc, unit_40369aa6799f
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_bee58d4ecc:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_f as unit_40369aa6799f
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_bee58d4ecc = True
    try:
        value_4 = local_t2p_l595_702cd2a90c_0
        value_5 = local_t2p_l596_a29b823e1a_1
        value_6 = unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_me_db6ed06c79(state, value_4, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7b8b44d932 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_7b8b44d932(state, local_t2p_l722_eadf510c11_0, local_t2p_l723_b1605f31d7_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_7b8b44d932"
    if not _by_value:
        local_t2p_l723_b1605f31d7_1 = local_t2p_l723_b1605f31d7_1._value if not local_t2p_l723_b1605f31d7_1._state else local_t2p_l723_b1605f31d7_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7b8b44d932, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7b8b44d932:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7b8b44d932 = True
    try:
        value_3 = local_t2p_l723_b1605f31d7_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value
