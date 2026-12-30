# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_8afd19e826 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_8afd19e826(state, local_t2p_l174_40543aba3e_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_8afd19e826"
    if not _by_value:
        local_t2p_l174_40543aba3e_0 = local_t2p_l174_40543aba3e_0._value if not local_t2p_l174_40543aba3e_0._state else local_t2p_l174_40543aba3e_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_8afd19e826, unit_6bc072ded3e4, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_8afd19e826:
        from harness._translated.units.vendor.loader.src.resolve_f377b9ae8f.functions import part_2 as unit_6bc072ded3e4
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_8afd19e826 = True
    try:
        value_2 = local_t2p_l174_40543aba3e_0
        value_3 = local_t2p_l174_40543aba3e_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "helperUrl_3136", value_4, True)
        value_6 = local_t2p_l174_40543aba3e_0
        def value_7():
            def invoke(argument0):
                return unit_6bc072ded3e4.fn_vendor_loader_src_resolve_ts_t2p_async_2_3ad427f0b2(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_6bc072ded3e4.fn_vendor_loader_src_resolve_ts_t2p_async_2_3ad427f0b2, invoke, clone, state._function_code(unit_6bc072ded3e4.fn_vendor_loader_src_resolve_ts_t2p_async_2_3ad427f0b2), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_f244bb22c0 = False
def fn_vendor_loader_src_resolve_ts_t2p_async_2_f244bb22c0(state, local_t2p_l185_cf50a3ed13_0, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_resolve_ts_t2p_async_2_f244bb22c0"
    if not _by_value:
        local_t2p_l185_cf50a3ed13_0 = local_t2p_l185_cf50a3ed13_0._value if not local_t2p_l185_cf50a3ed13_0._state else local_t2p_l185_cf50a3ed13_0.get()
    global _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_f244bb22c0, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_f244bb22c0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_resolve_ts_t2p_async_2_f244bb22c0 = True
    try:
        value_2 = local_t2p_l185_cf50a3ed13_0
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_2, value_3, True)
        return None
    except _Return as returned:
        return returned.value
