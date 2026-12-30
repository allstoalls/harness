# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_events_ts_t2p_module_r_dd1664d68e = False
def fn_vendor_cordis_src_events_ts_t2p_module_r_dd1664d68e(state):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_module_r_dd1664d68e"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_dd1664d68e, unit_5eff9a3dc39c
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_dd1664d68e:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_dd1664d68e = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_events_ts_t2p_async_96_daa1ed5f06 = False
def fn_vendor_cordis_src_events_ts_t2p_async_96_daa1ed5f06(state, local_t2p_l204_5d2babe075_0, local_t2p_l205_1523613f66_1, local_t2p_l206_5d7f623191_2, local_t2p_l207_f203ca8f52_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_96_daa1ed5f06"
    if not _by_value:
        local_t2p_l204_5d2babe075_0 = local_t2p_l204_5d2babe075_0._value if not local_t2p_l204_5d2babe075_0._state else local_t2p_l204_5d2babe075_0.get()
        local_t2p_l205_1523613f66_1 = local_t2p_l205_1523613f66_1._value if not local_t2p_l205_1523613f66_1._state else local_t2p_l205_1523613f66_1.get()
        local_t2p_l206_5d7f623191_2 = local_t2p_l206_5d7f623191_2._value if not local_t2p_l206_5d7f623191_2._state else local_t2p_l206_5d7f623191_2.get()
        local_t2p_l207_f203ca8f52_3 = local_t2p_l207_f203ca8f52_3._value if not local_t2p_l207_f203ca8f52_3._state else local_t2p_l207_f203ca8f52_3.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_daa1ed5f06, unit_930ccb153bdb, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_daa1ed5f06:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_2 as unit_930ccb153bdb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_96_daa1ed5f06 = True
    try:
        value_5 = local_t2p_l207_f203ca8f52_3
        value_6 = local_t2p_l207_f203ca8f52_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "hook_9632", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "removed", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_8, True)
        value_10 = not (value_9)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_12, True)
        value_14 = local_t2p_l207_f203ca8f52_3
        value_15 = local_t2p_l204_5d2babe075_0
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l205_1523613f66_1
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l206_5d7f623191_2
        value_20 = _Cell(value_19)
        def value_21(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_async_96_d797fbf46f(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                value_24 = capture1._value if not capture1._state else capture1.get()
                value_25 = _Cell(value_24)
                value_26 = capture2._value if not capture2._state else capture2.get()
                value_27 = _Cell(value_26)
                return value_21(value_23, value_25, value_27)
            return _Function(unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_async_96_d797fbf46f, invoke, clone, state._function_code(unit_930ccb153bdb.fn_vendor_cordis_src_events_ts_t2p_async_96_d797fbf46f), (state, capture0, capture1, capture2,))
        value_28 = value_21(value_16, value_18, value_20)
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_28, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_async_94_f16e851034 = False
def fn_vendor_cordis_src_events_ts_t2p_async_94_f16e851034(state, local_t2p_l245_2dbae27358_0, local_t2p_l246_0cb76d6b74_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_async_94_f16e851034"
    if not _by_value:
        local_t2p_l245_2dbae27358_0 = local_t2p_l245_2dbae27358_0._value if not local_t2p_l245_2dbae27358_0._state else local_t2p_l245_2dbae27358_0.get()
        local_t2p_l246_0cb76d6b74_1 = local_t2p_l246_0cb76d6b74_1._value if not local_t2p_l246_0cb76d6b74_1._state else local_t2p_l246_0cb76d6b74_1.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_f16e851034, unit_6c6a998cfa17, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_f16e851034:
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_e as unit_6c6a998cfa17
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_events_ts_t2p_async_94_f16e851034 = True
    try:
        value_3 = local_t2p_l246_0cb76d6b74_1
        value_4 = local_t2p_l246_0cb76d6b74_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "thisArg_9514", value_5, True)
        value_7 = local_t2p_l246_0cb76d6b74_1
        value_8 = local_t2p_l245_2dbae27358_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_6c6a998cfa17.fn_vendor_cordis_src_events_ts_t2p_async_94_ba0c86bb73(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_6c6a998cfa17.fn_vendor_cordis_src_events_ts_t2p_async_94_ba0c86bb73, invoke, clone, state._function_code(unit_6c6a998cfa17.fn_vendor_cordis_src_events_ts_t2p_async_94_ba0c86bb73), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_call_148_68fae32e86 = False
def fn_vendor_cordis_src_events_ts_t2p_call_148_68fae32e86(state, local_t2p_l660_4f8a1c8e3f_0, local_t2p_l661_e945fede9b_1, local_t2p_l662_a458eb8ed8_2, local_t2p_l663_97fcd78a94_3, local_t2p_l664_0e5f0726fa_4, local_t2p_l665_f03452befc_5, local_t2p_l666_e16dd55cc3_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_call_148_68fae32e86"
    if not _by_value:
        local_t2p_l660_4f8a1c8e3f_0 = local_t2p_l660_4f8a1c8e3f_0._value if not local_t2p_l660_4f8a1c8e3f_0._state else local_t2p_l660_4f8a1c8e3f_0.get()
        local_t2p_l661_e945fede9b_1 = local_t2p_l661_e945fede9b_1._value if not local_t2p_l661_e945fede9b_1._state else local_t2p_l661_e945fede9b_1.get()
        local_t2p_l662_a458eb8ed8_2 = local_t2p_l662_a458eb8ed8_2._value if not local_t2p_l662_a458eb8ed8_2._state else local_t2p_l662_a458eb8ed8_2.get()
        local_t2p_l663_97fcd78a94_3 = local_t2p_l663_97fcd78a94_3._value if not local_t2p_l663_97fcd78a94_3._state else local_t2p_l663_97fcd78a94_3.get()
        local_t2p_l664_0e5f0726fa_4 = local_t2p_l664_0e5f0726fa_4._value if not local_t2p_l664_0e5f0726fa_4._state else local_t2p_l664_0e5f0726fa_4.get()
        local_t2p_l665_f03452befc_5 = local_t2p_l665_f03452befc_5._value if not local_t2p_l665_f03452befc_5._state else local_t2p_l665_f03452befc_5.get()
        local_t2p_l666_e16dd55cc3_6 = local_t2p_l666_e16dd55cc3_6._value if not local_t2p_l666_e16dd55cc3_6._state else local_t2p_l666_e16dd55cc3_6.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_call_148_68fae32e86, unit_51fda80c043a, unit_ae8ac099c20e
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_call_148_68fae32e86:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_8 as unit_ae8ac099c20e
        _linked_fn_vendor_cordis_src_events_ts_t2p_call_148_68fae32e86 = True
    try:
        value_8 = local_t2p_l660_4f8a1c8e3f_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l661_e945fede9b_1
        value_11 = local_t2p_l662_a458eb8ed8_2
        value_12 = local_t2p_l666_e16dd55cc3_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l663_97fcd78a94_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l664_0e5f0726fa_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l665_f03452befc_5
        value_19 = local_t2p_l666_e16dd55cc3_6
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6(state, value_19, 0.0, True)
        value_21 = unit_ae8ac099c20e.fn_vendor_cordis_src_events_ts_t2p_fn_14869_8442befc83(state, value_9, value_10, value_11, value_13, value_15, value_17, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_construc_bb2c3ec34f = False
def fn_vendor_cordis_src_events_ts_t2p_construc_bb2c3ec34f(state, local_t2p_l846_4f06959680_0, local_t2p_l847_6e7a22aa7c_1, local_t2p_l848_a567c30fd7_2, local_t2p_l849_f06c4e3c00_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_construc_bb2c3ec34f"
    if not _by_value:
        local_t2p_l846_4f06959680_0 = local_t2p_l846_4f06959680_0._value if not local_t2p_l846_4f06959680_0._state else local_t2p_l846_4f06959680_0.get()
        local_t2p_l847_6e7a22aa7c_1 = local_t2p_l847_6e7a22aa7c_1._value if not local_t2p_l847_6e7a22aa7c_1._state else local_t2p_l847_6e7a22aa7c_1.get()
        local_t2p_l848_a567c30fd7_2 = local_t2p_l848_a567c30fd7_2._value if not local_t2p_l848_a567c30fd7_2._state else local_t2p_l848_a567c30fd7_2.get()
        local_t2p_l849_f06c4e3c00_3 = local_t2p_l849_f06c4e3c00_3._value if not local_t2p_l849_f06c4e3c00_3._state else local_t2p_l849_f06c4e3c00_3.get()
    global _linked_fn_vendor_cordis_src_events_ts_t2p_construc_bb2c3ec34f, unit_51fda80c043a, unit_b23a9ebe5ff3
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_construc_bb2c3ec34f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.events_183e510e64.functions import part_c as unit_b23a9ebe5ff3
        _linked_fn_vendor_cordis_src_events_ts_t2p_construc_bb2c3ec34f = True
    try:
        value_5 = local_t2p_l846_4f06959680_0
        value_6 = local_t2p_l847_6e7a22aa7c_1
        value_7 = local_t2p_l848_a567c30fd7_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = local_t2p_l849_f06c4e3c00_3
        value_10 = _Cell(value_9)
        value_11 = unit_b23a9ebe5ff3.fn_vendor_cordis_src_events_ts_t2p_ctor_644_84177a94c8(state, value_5, value_6, value_8, value_10, True)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_events_ts_t2p_module_r_7ca524b34b = False
def fn_vendor_cordis_src_events_ts_t2p_module_r_7ca524b34b(state):
    "Generated function: fn_vendor_cordis_src_events_ts_t2p_module_r_7ca524b34b"
    global _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_7ca524b34b, unit_2e5ff991553d
    if not _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_7ca524b34b:
        from harness._translated.units.vendor.cordis.src import events_183e510e64 as unit_2e5ff991553d
        _linked_fn_vendor_cordis_src_events_ts_t2p_module_r_7ca524b34b = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_events_ts_t2p_module_r_3ff1802b16
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
