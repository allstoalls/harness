# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_welcome_backend_operations_t2p_async_734_15ab1165a9 = False
def fn_welcome_backend_operations_t2p_async_734_15ab1165a9(state, local_t2p_l20193_c01ad7d6bc_0, local_t2p_l20194_485ebc2131_1, local_t2p_l20195_2ac60fa8de_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_15ab1165a9"
    global _linked_fn_welcome_backend_operations_t2p_async_734_15ab1165a9, unit_519ce1447911, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_734_15ab1165a9:
        from harness._translated.units.apps.desktop.src.welcome_backend_3be2ed6e33.functions import part_a as unit_519ce1447911
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_734_15ab1165a9 = True
    with state._heap.frame(state, (local_t2p_l20193_c01ad7d6bc_0, local_t2p_l20194_485ebc2131_1, local_t2p_l20195_2ac60fa8de_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20195_2ac60fa8de_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20195_2ac60fa8de_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l20193_c01ad7d6bc_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                value_12 = local_t2p_l20194_485ebc2131_1.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                def value_14(capture0, capture1):
                    def invoke(argument2):
                        return unit_519ce1447911.fn_welcome_backend_operations_t2p_async_734_d4f5112405(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _Cell(value_17)
                        return value_14(value_16, value_18)
                    return _Function(unit_519ce1447911.fn_welcome_backend_operations_t2p_async_734_d4f5112405, invoke, clone, state._function_code(unit_519ce1447911.fn_welcome_backend_operations_t2p_async_734_d4f5112405), (state, capture0, capture1,))
                value_19 = _roots.keep(value_14(value_11, value_13))
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_5, value_9, value_20)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_734_5dd54d01d2 = False
def fn_welcome_backend_operations_t2p_async_734_5dd54d01d2(state, local_t2p_l20228_5ffc6d881b_0, local_t2p_l20229_cfb93a0ed1_1, local_t2p_l20230_b6900e26e1_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_5dd54d01d2"
    global _linked_fn_welcome_backend_operations_t2p_async_734_5dd54d01d2, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_734_5dd54d01d2:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_734_5dd54d01d2 = True
    with state._heap.frame(state, (local_t2p_l20228_5ffc6d881b_0, local_t2p_l20229_cfb93a0ed1_1, local_t2p_l20230_b6900e26e1_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20230_b6900e26e1_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20230_b6900e26e1_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_5, value_9)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_welcome_backend_operations_t2p_async_734_3f899ade80 = False
def fn_welcome_backend_operations_t2p_async_734_3f899ade80(state, local_t2p_l20245_f969745774_0, local_t2p_l20246_f8964195c2_1, local_t2p_l20247_b6be15c2ff_2) -> None:
    "Generated function: fn_welcome_backend_operations_t2p_async_734_3f899ade80"
    global _linked_fn_welcome_backend_operations_t2p_async_734_3f899ade80, unit_a28d0c353178
    if not _linked_fn_welcome_backend_operations_t2p_async_734_3f899ade80:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_welcome_backend_operations_t2p_async_734_3f899ade80 = True
    with state._heap.frame(state, (local_t2p_l20245_f969745774_0, local_t2p_l20246_f8964195c2_1, local_t2p_l20247_b6be15c2ff_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_4 = local_t2p_l20247_b6be15c2ff_2.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l20247_b6be15c2ff_2.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_5, value_9)
            return None
        except _Return as returned:
            return returned.value
