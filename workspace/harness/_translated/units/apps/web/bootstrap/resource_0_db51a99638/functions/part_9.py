# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_resource_0_mjs_t2p_call_802____63ca366f6c = False
def fn_resource_0_mjs_t2p_call_802____63ca366f6c(state, local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1, local_t2p_l115_7d3eede67d_2, local_t2p_l116_1b5eaeac14_3, local_t2p_l117_eddef7ff3e_4, local_t2p_l118_0f6ac37989_5):
    "Generated function: fn_resource_0_mjs_t2p_call_802____63ca366f6c"
    global _linked_fn_resource_0_mjs_t2p_call_802____63ca366f6c, unit_36522bb3f655, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_802____63ca366f6c:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_802____63ca366f6c = True
    with state._heap.frame(state, (local_t2p_l113_2af19f2002_0, local_t2p_l114_c1b047f1d0_1, local_t2p_l115_7d3eede67d_2, local_t2p_l116_1b5eaeac14_3, local_t2p_l117_eddef7ff3e_4, local_t2p_l118_0f6ac37989_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l113_2af19f2002_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l114_c1b047f1d0_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l115_7d3eede67d_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l117_eddef7ff3e_4.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l116_1b5eaeac14_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l118_0f6ac37989_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l118_0f6ac37989_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_36522bb3f655.fn_resource_0_mjs_t2p_method_802____ca0a2c561d(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
                _stmt_stack[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_5399____4d7575059b = False
def fn_resource_0_mjs_t2p_call_5399____4d7575059b(state, local_t2p_l499_e1383f4d52_0, local_t2p_l500_93817ce5d7_1, local_t2p_l501_1fb8749e80_2, local_t2p_l502_99e128b1e4_3, local_t2p_l503_ed16e6bea3_4, local_t2p_l504_6040cb87d3_5):
    "Generated function: fn_resource_0_mjs_t2p_call_5399____4d7575059b"
    global _linked_fn_resource_0_mjs_t2p_call_5399____4d7575059b, unit_8bbb157562b1, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_call_5399____4d7575059b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_call_5399____4d7575059b = True
    with state._heap.frame(state, (local_t2p_l499_e1383f4d52_0, local_t2p_l500_93817ce5d7_1, local_t2p_l501_1fb8749e80_2, local_t2p_l502_99e128b1e4_3, local_t2p_l503_ed16e6bea3_4, local_t2p_l504_6040cb87d3_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l499_e1383f4d52_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l500_93817ce5d7_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l504_6040cb87d3_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l501_1fb8749e80_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l502_99e128b1e4_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l503_ed16e6bea3_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l504_6040cb87d3_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_fn_5399____f77c72b438(state, value_8, value_10, value_12, value_14, value_16, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_async_2401_2565_2646__e7e531e4aa = False
def fn_resource_0_mjs_t2p_async_2401_2565_2646__e7e531e4aa(state, local_t2p_l624_a8286437f2_0, local_t2p_l625_0c37b66775_1, local_t2p_l626_61cc1c48af_2, local_t2p_l627_ec02110cf1_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2565_2646__e7e531e4aa"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2565_2646__e7e531e4aa, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2565_2646__e7e531e4aa:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_2401_2565_2646__e7e531e4aa = True
    with state._heap.frame(state, (local_t2p_l624_a8286437f2_0, local_t2p_l625_0c37b66775_1, local_t2p_l626_61cc1c48af_2, local_t2p_l627_ec02110cf1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l627_ec02110cf1_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l627_ec02110cf1_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_6, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_async_2401_2496_2502__7a39be8b55 = False
def fn_resource_0_mjs_t2p_async_2401_2496_2502__7a39be8b55(state, local_t2p_l666_e16dd55cc3_0, local_t2p_l667_78a377b956_1, local_t2p_l668_105b601752_2, local_t2p_l669_b5eb9cb06d_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2496_2502__7a39be8b55"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2496_2502__7a39be8b55, unit_0f7ae018257e, unit_a28d0c353178, unit_de618a50001c, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2496_2502__7a39be8b55:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_async_2401_2496_2502__7a39be8b55 = True
    with state._heap.frame(state, (local_t2p_l666_e16dd55cc3_0, local_t2p_l667_78a377b956_1, local_t2p_l668_105b601752_2, local_t2p_l669_b5eb9cb06d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l669_b5eb9cb06d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:2496:2502:arrayPattern")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l669_b5eb9cb06d_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_382501____b1ccc45502(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_6, value_7, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l669_b5eb9cb06d_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l666_e16dd55cc3_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l667_78a377b956_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l668_105b601752_2.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                def value_23(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_async_2401_2496_2502__6e11098ded(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_24 = capture0.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture1.get()
                        value_27 = _Cell(value_26)
                        value_28 = capture2.get()
                        value_29 = _Cell(value_28)
                        return value_23(value_25, value_27, value_29)
                    return _Function(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_async_2401_2496_2502__6e11098ded, invoke, clone, state._function_code(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_async_2401_2496_2502__6e11098ded), (state, capture0, capture1, capture2,))
                value_30 = _roots.keep(value_23(value_18, value_20, value_22))
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushFinally_20355_6e2fc1502b(state, value_16, value_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l669_b5eb9cb06d_3.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l666_e16dd55cc3_0.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l667_78a377b956_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l668_105b601752_2.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                def value_41(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_0f7ae018257e.fn_resource_0_mjs_t2p_async_2401_2497_2501__8906a72664(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_42 = capture0.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture1.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture2.get()
                        value_47 = _Cell(value_46)
                        return value_41(value_43, value_45, value_47)
                    return _Function(unit_0f7ae018257e.fn_resource_0_mjs_t2p_async_2401_2497_2501__8906a72664, invoke, clone, state._function_code(unit_0f7ae018257e.fn_resource_0_mjs_t2p_async_2401_2497_2501__8906a72664), (state, capture0, capture1, capture2,))
                value_48 = _roots.keep(value_41(value_36, value_38, value_40))
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_34, value_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_async_3134_3312_4345__50269c7d94 = False
def fn_resource_0_mjs_t2p_async_3134_3312_4345__50269c7d94(state, local_t2p_l741_e8080ec6eb_0, local_t2p_l742_10aee942ea_1, local_t2p_l743_aba8945b7f_2, local_t2p_l744_2ee26dfba0_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_3134_3312_4345__50269c7d94"
    global _linked_fn_resource_0_mjs_t2p_async_3134_3312_4345__50269c7d94, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_3134_3312_4345__50269c7d94:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_3134_3312_4345__50269c7d94 = True
    with state._heap.frame(state, (local_t2p_l741_e8080ec6eb_0, local_t2p_l742_10aee942ea_1, local_t2p_l743_aba8945b7f_2, local_t2p_l744_2ee26dfba0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l744_2ee26dfba0_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l744_2ee26dfba0_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_6, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_3759____3d667a54f8 = False
def fn_resource_0_mjs_t2p_call_3759____3d667a54f8(state, local_t2p_l802_ff0ab0d4d6_0, local_t2p_l803_d977491218_1, local_t2p_l804_35ac0914a3_2, local_t2p_l805_7b21692dbc_3, local_t2p_l806_16615175a1_4, local_t2p_l807_11a7516021_5):
    "Generated function: fn_resource_0_mjs_t2p_call_3759____3d667a54f8"
    global _linked_fn_resource_0_mjs_t2p_call_3759____3d667a54f8, unit_2d3b924127bd
    if not _linked_fn_resource_0_mjs_t2p_call_3759____3d667a54f8:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        _linked_fn_resource_0_mjs_t2p_call_3759____3d667a54f8 = True
    with state._heap.frame(state, (local_t2p_l802_ff0ab0d4d6_0, local_t2p_l803_d977491218_1, local_t2p_l804_35ac0914a3_2, local_t2p_l805_7b21692dbc_3, local_t2p_l806_16615175a1_4, local_t2p_l807_11a7516021_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l802_ff0ab0d4d6_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l803_d977491218_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l807_11a7516021_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l804_35ac0914a3_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l805_7b21692dbc_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_fn_3759____92e31fe2ed(state, value_8, value_10, value_12, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_1633____d999431149 = False
def fn_resource_0_mjs_t2p_call_1633____d999431149(state, local_t2p_l1214_d0c12f42cc_0, local_t2p_l1215_3a5ab4ce02_1, local_t2p_l1216_857f50a0c3_2, local_t2p_l1217_1b81d688bf_3):
    "Generated function: fn_resource_0_mjs_t2p_call_1633____d999431149"
    global _linked_fn_resource_0_mjs_t2p_call_1633____d999431149, unit_0f7ae018257e, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_1633____d999431149:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_1633____d999431149 = True
    with state._heap.frame(state, (local_t2p_l1214_d0c12f42cc_0, local_t2p_l1215_3a5ab4ce02_1, local_t2p_l1216_857f50a0c3_2, local_t2p_l1217_1b81d688bf_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1217_1b81d688bf_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1214_d0c12f42cc_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1215_3a5ab4ce02_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1217_1b81d688bf_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_0f7ae018257e.fn_resource_0_mjs_t2p_fn_1633____5a8fc82aaf(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_19662____a7b144995d = False
def fn_resource_0_mjs_t2p_call_19662____a7b144995d(state, local_t2p_l1265_ed8f8ec145_0, local_t2p_l1266_4b898b4f34_1, local_t2p_l1267_d33e6ac9cb_2, local_t2p_l1268_099379b84d_3):
    "Generated function: fn_resource_0_mjs_t2p_call_19662____a7b144995d"
    global _linked_fn_resource_0_mjs_t2p_call_19662____a7b144995d, unit_a75de213592d
    if not _linked_fn_resource_0_mjs_t2p_call_19662____a7b144995d:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        _linked_fn_resource_0_mjs_t2p_call_19662____a7b144995d = True
    with state._heap.frame(state, (local_t2p_l1265_ed8f8ec145_0, local_t2p_l1266_4b898b4f34_1, local_t2p_l1267_d33e6ac9cb_2, local_t2p_l1268_099379b84d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1268_099379b84d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1265_ed8f8ec145_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1266_4b898b4f34_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1267_d33e6ac9cb_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a75de213592d.fn_resource_0_mjs_t2p_fn_19662____b72e9b1056(state, value_6, value_8, value_10, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_9549____db0dab85f3 = False
def fn_resource_0_mjs_t2p_call_9549____db0dab85f3(state, local_t2p_l1330_c9453930cf_0, local_t2p_l1331_4485f46601_1, local_t2p_l1332_d3a753b02b_2, local_t2p_l1333_9295fcca58_3, local_t2p_l1334_c303ee934b_4, local_t2p_l1335_3202cb875a_5, local_t2p_l1336_2c2947d66e_6, local_t2p_l1337_2c99b6794c_7):
    "Generated function: fn_resource_0_mjs_t2p_call_9549____db0dab85f3"
    global _linked_fn_resource_0_mjs_t2p_call_9549____db0dab85f3, unit_2d3b924127bd
    if not _linked_fn_resource_0_mjs_t2p_call_9549____db0dab85f3:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        _linked_fn_resource_0_mjs_t2p_call_9549____db0dab85f3 = True
    with state._heap.frame(state, (local_t2p_l1330_c9453930cf_0, local_t2p_l1331_4485f46601_1, local_t2p_l1332_d3a753b02b_2, local_t2p_l1333_9295fcca58_3, local_t2p_l1334_c303ee934b_4, local_t2p_l1335_3202cb875a_5, local_t2p_l1336_2c2947d66e_6, local_t2p_l1337_2c99b6794c_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1330_c9453930cf_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1331_4485f46601_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1332_d3a753b02b_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1333_9295fcca58_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1337_2c99b6794c_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1334_c303ee934b_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1335_3202cb875a_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_fn_9549____4c30f63632(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_9898____305d18fb58 = False
def fn_resource_0_mjs_t2p_call_9898____305d18fb58(state, local_t2p_l1508_b6b480bde9_0, local_t2p_l1509_b53483743d_1, local_t2p_l1510_6138a3bfe8_2, local_t2p_l1511_ccf4a2c3c8_3, local_t2p_l1512_9bdb08a4b7_4):
    "Generated function: fn_resource_0_mjs_t2p_call_9898____305d18fb58"
    global _linked_fn_resource_0_mjs_t2p_call_9898____305d18fb58, unit_8bbb157562b1, unit_e8a5ae1c6959
    if not _linked_fn_resource_0_mjs_t2p_call_9898____305d18fb58:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        _linked_fn_resource_0_mjs_t2p_call_9898____305d18fb58 = True
    with state._heap.frame(state, (local_t2p_l1508_b6b480bde9_0, local_t2p_l1509_b53483743d_1, local_t2p_l1510_6138a3bfe8_2, local_t2p_l1511_ccf4a2c3c8_3, local_t2p_l1512_9bdb08a4b7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1508_b6b480bde9_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1509_b53483743d_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1510_6138a3bfe8_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1511_ccf4a2c3c8_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1512_9bdb08a4b7_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_method_9898____1664d85e91(state, value_7, value_9, value_11, value_13, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_11741____5a5bd4f7bc = False
def fn_resource_0_mjs_t2p_fn_11741____5a5bd4f7bc(state, local_t2p_l1593_28a1848bf9_0, local_t2p_l1594_3dcc330c67_1, local_t2p_l1595_1da9b876fe_2, local_t2p_l1596_c4e2ed7e59_3, local_t2p_l1597_81ec187a82_4, local_t2p_l1598_3960fbc2a8_5, local_t2p_l1599_184872641d_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_11741____5a5bd4f7bc"
    global _linked_fn_resource_0_mjs_t2p_fn_11741____5a5bd4f7bc, unit_3d0c4d3b503e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_11741____5a5bd4f7bc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_11741____5a5bd4f7bc = True
    with state._heap.frame(state, (local_t2p_l1593_28a1848bf9_0, local_t2p_l1594_3dcc330c67_1, local_t2p_l1595_1da9b876fe_2, local_t2p_l1596_c4e2ed7e59_3, local_t2p_l1597_81ec187a82_4, local_t2p_l1598_3960fbc2a8_5, local_t2p_l1599_184872641d_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1599_184872641d_6.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("options")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("id")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l1594_3dcc330c67_1.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("id")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_15, value_20)
                        value_22 = value_21
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l1600_5e2900c696_23 = _roots.bind(_Cell(value_23))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        while True:
                            try:
                                value_25 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_25:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_26 = local_t2p_l1600_5e2900c696_23.get()
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_27)
                                    if value_28:
                                        def value_29():
                                            _stmt_stack.append([])
                                            try:
                                                value_30 = local_t2p_l1599_184872641d_6.get()
                                                _stmt_stack[-1].append(value_30)
                                                value_31 = _Cell(value_30)
                                                _stmt_stack[-1].append(value_31)
                                                value_32 = _Cell("options")
                                                _stmt_stack[-1].append(value_32)
                                                value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_31, value_32)
                                                _stmt_stack[-1].append(value_33)
                                                value_34 = _Cell(value_33)
                                                _stmt_stack[-1].append(value_34)
                                                value_35 = _Cell("key")
                                                _stmt_stack[-1].append(value_35)
                                                value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_34, value_35)
                                                _stmt_stack[-1].append(value_36)
                                                value_37 = _Cell(value_36)
                                                _stmt_stack[-1].append(value_37)
                                                value_38 = local_t2p_l1594_3dcc330c67_1.get()
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = _Cell(value_38)
                                                _stmt_stack[-1].append(value_39)
                                                value_40 = _Cell("key")
                                                _stmt_stack[-1].append(value_40)
                                                value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_39, value_40)
                                                _stmt_stack[-1].append(value_41)
                                                value_42 = _Cell(value_41)
                                                _stmt_stack[-1].append(value_42)
                                                value_43 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_37, value_42)
                                                value_44 = value_43
                                                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_44,))
                                                _stmt_stack[-1].append(value_45)
                                                local_t2p_l1600_5e2900c696_23.value = value_45
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_29()
                                    else:
                                        def value_46():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_46()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_47 = local_t2p_l1600_5e2900c696_23.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_48)
                                    if value_49:
                                        def value_50():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_51 = local_t2p_l1599_184872641d_6.get()
                                                        _stmt_stack[-1].append(value_51)
                                                        value_52 = _Cell(value_51)
                                                        _stmt_stack[-1].append(value_52)
                                                        value_53 = _Cell("options")
                                                        _stmt_stack[-1].append(value_53)
                                                        value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_52, value_53)
                                                        _stmt_stack[-1].append(value_54)
                                                        value_55 = _Cell(value_54)
                                                        _stmt_stack[-1].append(value_55)
                                                        value_56 = _Cell("priority")
                                                        _stmt_stack[-1].append(value_56)
                                                        value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_55, value_56)
                                                        _stmt_stack[-1].append(value_57)
                                                        local_t2p_l1601_90253dd017_57 = value_57
                                                        _roots.scopes[-1].append(local_t2p_l1601_90253dd017_57)
                                                    value_59 = local_t2p_l1601_90253dd017_57
                                                    value_60 = value_59.tag
                                                    value_61 = value_60 == 0
                                                    value_62 = value_61
                                                    if not value_61:
                                                        value_63 = local_t2p_l1601_90253dd017_57
                                                        value_64 = value_63.tag
                                                        value_65 = value_64 == 1
                                                        value_62 = value_65
                                                    if value_62:
                                                        value_67 = 0.0
                                                        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_67,))
                                                        _stmt_stack[-1].append(value_68)
                                                        value_66 = value_68
                                                    else:
                                                        value_69 = local_t2p_l1601_90253dd017_57
                                                        value_66 = value_69
                                                    value_70 = _roots.keep(value_66)
                                                value_71 = _Cell(value_70)
                                                _stmt_stack[-1].append(value_71)
                                                value_72 = local_t2p_l1595_1da9b876fe_2.get()
                                                _stmt_stack[-1].append(value_72)
                                                value_73 = _Cell(value_72)
                                                _stmt_stack[-1].append(value_73)
                                                value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73)
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = _Cell(value_74)
                                                _stmt_stack[-1].append(value_75)
                                                value_76 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_71, value_75)
                                                value_77 = value_76
                                                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_77,))
                                                _stmt_stack[-1].append(value_78)
                                                local_t2p_l1600_5e2900c696_23.value = value_78
                                        value_50()
                                    else:
                                        def value_79():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_79()
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                pass
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_80 = local_t2p_l1600_5e2900c696_23.get()
                    _stmt_stack[-1].append(value_80)
                    value_81 = value_80
                _roots.operands[0].append(value_81)
                return value_81
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_method_14565____faea7b289e = False
def fn_resource_0_mjs_t2p_method_14565____faea7b289e(state, local_t2p_l1964_7d83f17a53_0, local_t2p_l1965_cec1d26e1f_1, local_t2p_l1966_03eb18d02c_2, local_t2p_l1967_f4d726422e_3, local_t2p_l1968_aa7fe8e065_4):
    "Generated function: fn_resource_0_mjs_t2p_method_14565____faea7b289e"
    global _linked_fn_resource_0_mjs_t2p_method_14565____faea7b289e, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_14565____faea7b289e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_14565____faea7b289e = True
    with state._heap.frame(state, (local_t2p_l1964_7d83f17a53_0, local_t2p_l1965_cec1d26e1f_1, local_t2p_l1966_03eb18d02c_2, local_t2p_l1967_f4d726422e_3, local_t2p_l1968_aa7fe8e065_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_6 = local_t2p_l1967_f4d726422e_3.get()
                                        _stmt_stack[-1].append(value_6)
                                        value_7 = _Cell(value_6)
                                        _stmt_stack[-1].append(value_7)
                                        value_8 = _Cell("records")
                                        _stmt_stack[-1].append(value_8)
                                        value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                                        _stmt_stack[-1].append(value_9)
                                        local_t2p_l1969_f58017f353_9 = value_9
                                        _roots.scopes[-1].append(local_t2p_l1969_f58017f353_9)
                                    with _roots.heap.statement_context:
                                        value_11 = local_t2p_l1969_f58017f353_9
                                        value_12 = _Cell(value_11)
                                        _stmt_stack[-1].append(value_12)
                                        value_13 = "get"
                                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                                        _stmt_stack[-1].append(value_14)
                                        value_15 = _Cell(value_14)
                                        _stmt_stack[-1].append(value_15)
                                        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                                        _stmt_stack[-1].append(value_16)
                                        local_t2p_l1970_b71adb3bff_16 = value_16
                                        _roots.scopes[-1].append(local_t2p_l1970_b71adb3bff_16)
                                    with _roots.heap.statement_context:
                                        value_18 = local_t2p_l1969_f58017f353_9
                                        value_19 = _Cell(value_18)
                                        _stmt_stack[-1].append(value_19)
                                        value_20 = local_t2p_l1970_b71adb3bff_16
                                        value_21 = _Cell(value_20)
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                                        _stmt_stack[-1].append(value_22)
                                        local_t2p_l1971_717629dd55_22 = value_22
                                        _roots.scopes[-1].append(local_t2p_l1971_717629dd55_22)
                                    value_24 = local_t2p_l1971_717629dd55_22
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = local_t2p_l1969_f58017f353_9
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = local_t2p_l1970_b71adb3bff_16
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_30 = local_t2p_l1968_aa7fe8e065_4.get()
                                            value_31 = _Cell(value_30)
                                            value_32 = _Vector([value_31], 1)
                                            local_t2p_l1972_777f13de07_32 = _roots.bind(_Cell(value_32))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_34 = _roots.keep(local_t2p_l1972_777f13de07_32)
                                        value_35 = value_34
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = value_37
                                local_t2p_l1973_2f094d1985_38 = value_38
                                _roots.scopes[-1].append(local_t2p_l1973_2f094d1985_38)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_40 = local_t2p_l1973_2f094d1985_38
                            value_41 = value_40.tag
                            value_42 = value_41 == 0
                            value_43 = value_42
                            if not value_42:
                                value_44 = local_t2p_l1973_2f094d1985_38
                                value_45 = value_44.tag
                                value_46 = value_45 == 1
                                value_43 = value_46
                            if value_43:
                                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_48)
                                value_47 = value_48
                            else:
                                value_49 = local_t2p_l1973_2f094d1985_38
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell("entries")
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_50, value_51)
                                _stmt_stack[-1].append(value_52)
                                value_47 = value_52
                            value_53 = _roots.keep(value_47)
                        local_t2p_l1974_d7cbbe605a_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l1974_d7cbbe605a_53)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = local_t2p_l1974_d7cbbe605a_53
                    value_56 = value_55.tag
                    value_57 = value_56 == 0
                    value_58 = value_57
                    if not value_57:
                        value_59 = local_t2p_l1974_d7cbbe605a_53
                        value_60 = value_59.tag
                        value_61 = value_60 == 1
                        value_58 = value_61
                    if value_58:
                        value_63 = local_t2p_l1965_cec1d26e1f_1.get()
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64)
                        _stmt_stack[-1].append(value_65)
                        value_62 = value_65
                    else:
                        value_66 = local_t2p_l1974_d7cbbe605a_53
                        value_62 = value_66
                    value_67 = _roots.keep(value_62)
                _roots.operands[0].append(value_67)
                return value_67
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_68)
                return value_68
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_14628____7d4bf1dbe4 = False
def fn_resource_0_mjs_t2p_call_14628____7d4bf1dbe4(state, local_t2p_l2019_15fb981a03_0, local_t2p_l2020_a4e788f130_1, local_t2p_l2021_6c11494aa6_2, local_t2p_l2022_abd7266ad3_3, local_t2p_l2023_216a383f8e_4):
    "Generated function: fn_resource_0_mjs_t2p_call_14628____7d4bf1dbe4"
    global _linked_fn_resource_0_mjs_t2p_call_14628____7d4bf1dbe4, unit_48257737a064, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_14628____7d4bf1dbe4:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_14628____7d4bf1dbe4 = True
    with state._heap.frame(state, (local_t2p_l2019_15fb981a03_0, local_t2p_l2020_a4e788f130_1, local_t2p_l2021_6c11494aa6_2, local_t2p_l2022_abd7266ad3_3, local_t2p_l2023_216a383f8e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2019_15fb981a03_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2020_a4e788f130_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2021_6c11494aa6_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2022_abd7266ad3_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2023_216a383f8e_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_48257737a064.fn_resource_0_mjs_t2p_method_14628____e471987e4c(state, value_7, value_9, value_11, value_13, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_16363____187eba57eb = False
def fn_resource_0_mjs_t2p_call_16363____187eba57eb(state, local_t2p_l2220_a1cb645d3d_0, local_t2p_l2221_8df52da5c4_1, local_t2p_l2222_483c1c1ad0_2, local_t2p_l2223_9cfcc964e7_3, local_t2p_l2224_9f4ab76236_4, local_t2p_l2225_53e40170c7_5, local_t2p_l2226_f180f521b0_6):
    "Generated function: fn_resource_0_mjs_t2p_call_16363____187eba57eb"
    global _linked_fn_resource_0_mjs_t2p_call_16363____187eba57eb, unit_2d3b924127bd, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_16363____187eba57eb:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_16363____187eba57eb = True
    with state._heap.frame(state, (local_t2p_l2220_a1cb645d3d_0, local_t2p_l2221_8df52da5c4_1, local_t2p_l2222_483c1c1ad0_2, local_t2p_l2223_9cfcc964e7_3, local_t2p_l2224_9f4ab76236_4, local_t2p_l2225_53e40170c7_5, local_t2p_l2226_f180f521b0_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2220_a1cb645d3d_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2221_8df52da5c4_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2222_483c1c1ad0_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2226_f180f521b0_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2223_9cfcc964e7_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2224_9f4ab76236_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l2226_f180f521b0_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_fn_16363____abac6b2e11(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_17491____c8dadab322 = False
def fn_resource_0_mjs_t2p_fn_17491____c8dadab322(state, local_t2p_l2478_b2fda79303_0, local_t2p_l2479_deeb509f92_1, local_t2p_l2480_39ca7350e3_2, local_t2p_l2481_fb58b9ced0_3, local_t2p_l2482_0eba94ae0f_4, local_t2p_l2483_0218ec63cd_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_17491____c8dadab322"
    global _linked_fn_resource_0_mjs_t2p_fn_17491____c8dadab322, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_17491____c8dadab322:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_17491____c8dadab322 = True
    with state._heap.frame(state, (local_t2p_l2478_b2fda79303_0, local_t2p_l2479_deeb509f92_1, local_t2p_l2480_39ca7350e3_2, local_t2p_l2481_fb58b9ced0_3, local_t2p_l2482_0eba94ae0f_4, local_t2p_l2483_0218ec63cd_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l2479_deeb509f92_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("mutateListeners")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l2484_685fbd6362_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l2484_685fbd6362_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l2484_685fbd6362_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "delete"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l2485_7e5f9709db_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l2485_7e5f9709db_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l2484_685fbd6362_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l2485_7e5f9709db_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l2486_f5e8b2ce39_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l2486_f5e8b2ce39_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l2486_f5e8b2ce39_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l2484_685fbd6362_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l2485_7e5f9709db_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l2480_39ca7350e3_2.get()
                            value_32 = _Cell(value_31)
                            value_33 = _Vector([value_32], 1)
                            local_t2p_l2487_86a6c07906_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l2487_86a6c07906_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_26, value_28, value_30, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_40)
                return value_40
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_method_18057____ee81e3c024 = False
def fn_resource_0_mjs_t2p_method_18057____ee81e3c024(state, local_t2p_l2598_5110a52ad7_0, local_t2p_l2599_945dfb595f_1, local_t2p_l2600_2d595c7e9d_2, local_t2p_l2601_3d6a60b0eb_3, local_t2p_l2602_68ee85f8b3_4):
    "Generated function: fn_resource_0_mjs_t2p_method_18057____ee81e3c024"
    global _linked_fn_resource_0_mjs_t2p_method_18057____ee81e3c024, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_18057____ee81e3c024:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_18057____ee81e3c024 = True
    with state._heap.frame(state, (local_t2p_l2598_5110a52ad7_0, local_t2p_l2599_945dfb595f_1, local_t2p_l2600_2d595c7e9d_2, local_t2p_l2601_3d6a60b0eb_3, local_t2p_l2602_68ee85f8b3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2602_68ee85f8b3_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("store")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = 0.0
                                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_11,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_13)
                            value_14 = value_13
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_10, value_15)
                        value_17 = not (value_16)
                        value_18 = value_17
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2603_084089738a_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2603_084089738a_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l2603_084089738a_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_22)
                    if value_23:
                        value_25 = local_t2p_l2602_68ee85f8b3_4.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("store")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_26, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_129009____7c55b82138(state, value_29)
                        value_31 = value_30
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = "function"
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_34,))
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_33, value_36)
                        value_38 = not (value_37)
                        value_39 = value_38
                        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_39,))
                        _stmt_stack[-1].append(value_40)
                        value_24 = value_40
                    else:
                        value_41 = local_t2p_l2603_084089738a_19
                        value_24 = value_41
                    value_42 = _roots.keep(value_24)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_43)
                if value_44:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_45 = _Cell("pinned")
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(False)
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_45, value_46)
                            _stmt_stack[-1].append(value_47)
                            local_t2p_l2604_3f0dd93e69_47 = value_47
                            _roots.scopes[-1].append(local_t2p_l2604_3f0dd93e69_47)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_49 = local_t2p_l2604_3f0dd93e69_47
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_51 = local_t2p_l2601_3d6a60b0eb_3.get()
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell("handleScopes")
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_52, value_53)
                                    _stmt_stack[-1].append(value_54)
                                    local_t2p_l2605_62ffa0b13a_54 = value_54
                                    _roots.scopes[-1].append(local_t2p_l2605_62ffa0b13a_54)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_56 = local_t2p_l2605_62ffa0b13a_54
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = "get"
                                    value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_58,))
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_57, value_60)
                                    _stmt_stack[-1].append(value_61)
                                    local_t2p_l2606_482246a2f6_61 = value_61
                                    _roots.scopes[-1].append(local_t2p_l2606_482246a2f6_61)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_63 = local_t2p_l2605_62ffa0b13a_54
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = local_t2p_l2606_482246a2f6_61
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_64, value_66)
                                    _stmt_stack[-1].append(value_67)
                                    local_t2p_l2607_9cdcf8c05f_67 = value_67
                                    _roots.scopes[-1].append(local_t2p_l2607_9cdcf8c05f_67)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_69 = local_t2p_l2607_9cdcf8c05f_67
                                value_70 = _Cell(value_69)
                                _stmt_stack[-1].append(value_70)
                                value_71 = local_t2p_l2605_62ffa0b13a_54
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = local_t2p_l2606_482246a2f6_61
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_75 = local_t2p_l2602_68ee85f8b3_4.get()
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = _Cell("store")
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_76, value_77)
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = _Cell(value_78)
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = _roots.keep(_Vector([value_79], 1))
                                        local_t2p_l2608_4d9e846211_80 = _roots.bind(_Cell(value_80))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_82 = _roots.keep(local_t2p_l2608_4d9e846211_80)
                                    value_83 = value_82
                                value_84 = _Cell(value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_70, value_72, value_74, value_84)
                                _stmt_stack[-1].append(value_85)
                                value_86 = value_85
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_50, value_87)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_89 = local_t2p_l2604_3f0dd93e69_47
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_90)
                                    _stmt_stack[-1].append(value_91)
                                    local_t2p_l2609_de61bbf02c_91 = value_91
                                    _roots.scopes[-1].append(local_t2p_l2609_de61bbf02c_91)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_93 = local_t2p_l2609_de61bbf02c_91
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_94)
                                if value_95:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_97 = local_t2p_l2604_3f0dd93e69_47
                                            value_98 = _Cell(value_97)
                                            _stmt_stack[-1].append(value_98)
                                            value_99 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_98)
                                            _stmt_stack[-1].append(value_99)
                                            local_t2p_l2610_fca7191765_99 = value_99
                                            _roots.scopes[-1].append(local_t2p_l2610_fca7191765_99)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_101 = "count"
                                            value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_101,))
                                            local_t2p_l2611_006dd8deff_102 = value_102
                                            _roots.scopes[-1].append(local_t2p_l2611_006dd8deff_102)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_104 = local_t2p_l2610_fca7191765_99
                                            value_105 = _Cell(value_104)
                                            _stmt_stack[-1].append(value_105)
                                            value_106 = local_t2p_l2611_006dd8deff_102
                                            value_107 = _Cell(value_106)
                                            _stmt_stack[-1].append(value_107)
                                            value_108 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_345123____7c542ff6c5(state, value_105, value_107)
                                            _stmt_stack[-1].append(value_108)
                                            value_109 = _Cell(value_108)
                                            _stmt_stack[-1].append(value_109)
                                            value_110 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_151845____8f0bb978a4(state, value_109)
                                            _stmt_stack[-1].append(value_110)
                                            local_t2p_l2612_d68874409b_110 = value_110
                                            _roots.scopes[-1].append(local_t2p_l2612_d68874409b_110)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_112 = local_t2p_l2612_d68874409b_110
                                            value_113 = _Cell(value_112)
                                            _stmt_stack[-1].append(value_113)
                                            value_114 = _Cell(-1.0)
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_153040____c77a5aa18d(state, value_113, value_114)
                                            _stmt_stack[-1].append(value_115)
                                            local_t2p_l2613_c60f8bb757_115 = value_115
                                            _roots.scopes[-1].append(local_t2p_l2613_c60f8bb757_115)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_117 = local_t2p_l2610_fca7191765_99
                                            value_118 = _Cell(value_117)
                                            _stmt_stack[-1].append(value_118)
                                            value_119 = local_t2p_l2611_006dd8deff_102
                                            value_120 = _Cell(value_119)
                                            _stmt_stack[-1].append(value_120)
                                            value_121 = local_t2p_l2613_c60f8bb757_115
                                            value_122 = _Cell(value_121)
                                            _stmt_stack[-1].append(value_122)
                                            value_123 = _Cell(True)
                                            _stmt_stack[-1].append(value_123)
                                            value_124 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_118, value_120, value_122, value_123)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_125 = local_t2p_l2613_c60f8bb757_115
                                        value_126 = value_125
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = 0.0
                                    value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_128,))
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell(value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_127, value_130)
                                    value_132 = value_131
                                    value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_132,))
                                    _stmt_stack[-1].append(value_133)
                                    value_96 = value_133
                                else:
                                    value_134 = local_t2p_l2609_de61bbf02c_91
                                    value_96 = value_134
                                value_135 = _roots.keep(value_96)
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_136)
                            if value_137:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_138 = local_t2p_l2601_3d6a60b0eb_3.get()
                                            _stmt_stack[-1].append(value_138)
                                            value_139 = _Cell(value_138)
                                            _stmt_stack[-1].append(value_139)
                                            value_140 = _Cell("handleScopes")
                                            _stmt_stack[-1].append(value_140)
                                            value_141 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_139, value_140)
                                            _stmt_stack[-1].append(value_141)
                                            local_t2p_l2614_64b6db43fa_141 = value_141
                                            _roots.scopes[-1].append(local_t2p_l2614_64b6db43fa_141)
                                        with _roots.heap.statement_context:
                                            value_143 = local_t2p_l2614_64b6db43fa_141
                                            value_144 = _Cell(value_143)
                                            _stmt_stack[-1].append(value_144)
                                            value_145 = "delete"
                                            value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_145,))
                                            _stmt_stack[-1].append(value_146)
                                            value_147 = _Cell(value_146)
                                            _stmt_stack[-1].append(value_147)
                                            value_148 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_144, value_147)
                                            _stmt_stack[-1].append(value_148)
                                            local_t2p_l2615_2f658c6c21_148 = value_148
                                            _roots.scopes[-1].append(local_t2p_l2615_2f658c6c21_148)
                                        with _roots.heap.statement_context:
                                            value_150 = local_t2p_l2614_64b6db43fa_141
                                            value_151 = _Cell(value_150)
                                            _stmt_stack[-1].append(value_151)
                                            value_152 = local_t2p_l2615_2f658c6c21_148
                                            value_153 = _Cell(value_152)
                                            _stmt_stack[-1].append(value_153)
                                            value_154 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_151, value_153)
                                            _stmt_stack[-1].append(value_154)
                                            local_t2p_l2616_97124c5666_154 = value_154
                                            _roots.scopes[-1].append(local_t2p_l2616_97124c5666_154)
                                        value_156 = local_t2p_l2616_97124c5666_154
                                        value_157 = _Cell(value_156)
                                        _stmt_stack[-1].append(value_157)
                                        value_158 = local_t2p_l2614_64b6db43fa_141
                                        value_159 = _Cell(value_158)
                                        _stmt_stack[-1].append(value_159)
                                        value_160 = local_t2p_l2615_2f658c6c21_148
                                        value_161 = _Cell(value_160)
                                        _stmt_stack[-1].append(value_161)
                                        def value_162():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_163 = local_t2p_l2602_68ee85f8b3_4.get()
                                                    _stmt_stack[-1].append(value_163)
                                                    value_164 = _Cell(value_163)
                                                    _stmt_stack[-1].append(value_164)
                                                    value_165 = _Cell("store")
                                                    _stmt_stack[-1].append(value_165)
                                                    value_166 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_164, value_165)
                                                    _stmt_stack[-1].append(value_166)
                                                    value_167 = _Cell(value_166)
                                                    _stmt_stack[-1].append(value_167)
                                                    value_168 = _roots.keep(_Vector([value_167], 1))
                                                    local_t2p_l2617_1742403929_168 = _roots.bind(_Cell(value_168))
                                                value_170 = _roots.keep(local_t2p_l2617_1742403929_168)
                                                value_171 = value_170
                                            return value_171
                                        value_172 = _roots.keep(value_162())
                                        value_173 = _Cell(value_172)
                                        _stmt_stack[-1].append(value_173)
                                        value_174 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_157, value_159, value_161, value_173)
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = value_174
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_176 = local_t2p_l2601_3d6a60b0eb_3.get()
                        local_t2p_l2618_c3eb5c4157_176 = value_176
                        _roots.scopes[-1].append(local_t2p_l2618_c3eb5c4157_176)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_178 = local_t2p_l2618_c3eb5c4157_176
                        value_179 = _Cell(value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = "releaseChildren"
                        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_180,))
                        _stmt_stack[-1].append(value_181)
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_179, value_182)
                        _stmt_stack[-1].append(value_183)
                        local_t2p_l2619_66cc41cc57_183 = value_183
                        _roots.scopes[-1].append(local_t2p_l2619_66cc41cc57_183)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_185 = local_t2p_l2618_c3eb5c4157_176
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = local_t2p_l2619_66cc41cc57_183
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_186, value_188)
                        _stmt_stack[-1].append(value_189)
                        local_t2p_l2620_8127273fb5_189 = value_189
                        _roots.scopes[-1].append(local_t2p_l2620_8127273fb5_189)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_191 = local_t2p_l2620_8127273fb5_189
                    value_192 = _Cell(value_191)
                    _stmt_stack[-1].append(value_192)
                    value_193 = local_t2p_l2618_c3eb5c4157_176
                    value_194 = _Cell(value_193)
                    _stmt_stack[-1].append(value_194)
                    value_195 = local_t2p_l2619_66cc41cc57_183
                    value_196 = _Cell(value_195)
                    _stmt_stack[-1].append(value_196)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_197 = local_t2p_l2602_68ee85f8b3_4.get()
                            _stmt_stack[-1].append(value_197)
                            value_198 = _Cell(value_197)
                            _stmt_stack[-1].append(value_198)
                            value_199 = _Cell("children")
                            _stmt_stack[-1].append(value_199)
                            value_200 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_198, value_199)
                            _stmt_stack[-1].append(value_200)
                            value_201 = _Cell(value_200)
                            _stmt_stack[-1].append(value_201)
                            value_202 = _roots.keep(_Vector([value_201], 1))
                            local_t2p_l2621_c967de8961_202 = _roots.bind(_Cell(value_202))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_204 = _roots.keep(local_t2p_l2621_c967de8961_202)
                        value_205 = value_204
                    value_206 = _Cell(value_205)
                    _stmt_stack[-1].append(value_206)
                    value_207 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_192, value_194, value_196, value_206)
                    _stmt_stack[-1].append(value_207)
                    value_208 = value_207
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_209)
                return value_209
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_method_18959____ff52b196f4 = False
def fn_resource_0_mjs_t2p_method_18959____ff52b196f4(state, local_t2p_l2708_7eb380109d_0, local_t2p_l2709_eb56a9f3e5_1, local_t2p_l2710_67b7d7cf94_2, local_t2p_l2711_8a6a3db1e7_3, local_t2p_l2712_173d379e21_4):
    "Generated function: fn_resource_0_mjs_t2p_method_18959____ff52b196f4"
    global _linked_fn_resource_0_mjs_t2p_method_18959____ff52b196f4, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_18959____ff52b196f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_18959____ff52b196f4 = True
    with state._heap.frame(state, (local_t2p_l2708_7eb380109d_0, local_t2p_l2709_eb56a9f3e5_1, local_t2p_l2710_67b7d7cf94_2, local_t2p_l2711_8a6a3db1e7_3, local_t2p_l2712_173d379e21_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("record")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2713_4d73d1a0a8_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2713_4d73d1a0a8_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l2713_4d73d1a0a8_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l2711_8a6a3db1e7_3.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("factories")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l2714_5f09b40455_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l2714_5f09b40455_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l2714_5f09b40455_15
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = "get"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_18, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l2715_8533fecfc4_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l2715_8533fecfc4_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l2714_5f09b40455_15
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l2715_8533fecfc4_22
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_25, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l2716_054f26c0c1_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l2716_054f26c0c1_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = local_t2p_l2716_054f26c0c1_28
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l2714_5f09b40455_15
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l2715_8533fecfc4_22
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        try:
                            value_36 = local_t2p_l2712_173d379e21_4.get()
                            value_37 = _Cell(value_36)
                            value_38 = _Vector([value_37], 1)
                            local_t2p_l2717_54581630c9_38 = _roots.bind(_Cell(value_38))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l2717_54581630c9_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_31, value_33, value_35, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = value_43
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_47 = local_t2p_l2713_4d73d1a0a8_8
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                with _roots.heap.scope_context:
                    try:
                        value_51 = 0.0
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_51,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_53)
                    value_54 = value_53
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_50, value_55)
                value_57 = value_56
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_57,))
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_59)
                if value_60:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_61)
                                            local_t2p_l2718_f163cd2b53_61 = value_61
                                            _roots.scopes[-1].append(local_t2p_l2718_f163cd2b53_61)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_63 = local_t2p_l2718_f163cd2b53_61
                                            value_64 = _Cell(value_63)
                                            _stmt_stack[-1].append(value_64)
                                            value_65 = _Cell("definition")
                                            _stmt_stack[-1].append(value_65)
                                            def value_66():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_67 = 0.0
                                                        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_67,))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                    _stmt_stack[-1].append(value_69)
                                                    value_70 = value_69
                                                return value_70
                                            value_71 = _roots.keep(value_66())
                                            value_72 = _Cell(value_71)
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_64, value_65, value_72)
                                        _stmt_stack.append([])
                                        try:
                                            value_74 = local_t2p_l2718_f163cd2b53_61
                                            value_75 = _Cell(value_74)
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = _Cell("version")
                                            _stmt_stack[-1].append(value_76)
                                            value_77 = 0.0
                                            value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_77,))
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = _Cell(value_78)
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_75, value_76, value_79)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_81 = local_t2p_l2718_f163cd2b53_61
                                            value_82 = _Cell(value_81)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = _Cell("listeners")
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = _Cell("Set")
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = _Cell(True)
                                            _stmt_stack[-1].append(value_85)
                                            value_86 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_84, value_85)
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = _Cell(value_86)
                                            _stmt_stack[-1].append(value_87)
                                            def value_88():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_89 = _Vector([], 0)
                                                        local_t2p_l2719_2e5d3ec7e6_89 = _roots.bind(_Cell(value_89))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_91 = _roots.keep(local_t2p_l2719_2e5d3ec7e6_89)
                                                    value_92 = value_91
                                                return value_92
                                            value_93 = _roots.keep(value_88())
                                            value_94 = _Cell(value_93)
                                            _stmt_stack[-1].append(value_94)
                                            value_95 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_87, value_94)
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = _Cell(value_95)
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_82, value_83, value_96)
                                        value_98 = local_t2p_l2718_f163cd2b53_61
                                        value_99 = value_98
                                    local_t2p_l2720_85a5ab0bdf_99 = value_99
                                    _roots.scopes[-1].append(local_t2p_l2720_85a5ab0bdf_99)
                                _stmt_stack.append([])
                                try:
                                    value_101 = local_t2p_l2713_4d73d1a0a8_8
                                    value_102 = _Cell(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = local_t2p_l2720_85a5ab0bdf_99
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_102, value_104)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_106 = local_t2p_l2720_85a5ab0bdf_99
                                value_107 = value_106
                            value_108 = _roots.keep(value_107)
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_109 = local_t2p_l2711_8a6a3db1e7_3.get()
                                _stmt_stack[-1].append(value_109)
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = _Cell("factories")
                                _stmt_stack[-1].append(value_111)
                                value_112 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_110, value_111)
                                _stmt_stack[-1].append(value_112)
                                local_t2p_l2721_d5b2e90a01_112 = value_112
                                _roots.scopes[-1].append(local_t2p_l2721_d5b2e90a01_112)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_114 = local_t2p_l2721_d5b2e90a01_112
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = "set"
                                value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_116,))
                                _stmt_stack[-1].append(value_117)
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_115, value_118)
                                _stmt_stack[-1].append(value_119)
                                local_t2p_l2722_c8511b3ffc_119 = value_119
                                _roots.scopes[-1].append(local_t2p_l2722_c8511b3ffc_119)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_121 = local_t2p_l2721_d5b2e90a01_112
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = local_t2p_l2722_c8511b3ffc_119
                                value_124 = _Cell(value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_122, value_124)
                                _stmt_stack[-1].append(value_125)
                                local_t2p_l2723_335b374f26_125 = value_125
                                _roots.scopes[-1].append(local_t2p_l2723_335b374f26_125)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_127 = local_t2p_l2723_335b374f26_125
                            value_128 = _Cell(value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = local_t2p_l2721_d5b2e90a01_112
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = local_t2p_l2722_c8511b3ffc_119
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_133 = local_t2p_l2712_173d379e21_4.get()
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = _Cell(value_133)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = local_t2p_l2713_4d73d1a0a8_8
                                    value_136 = _Cell(value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell(value_137)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = _roots.keep(_Vector([value_134, value_138], 2))
                                    local_t2p_l2724_7a41f7a24a_139 = _roots.bind(_Cell(value_139))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_141 = _roots.keep(local_t2p_l2724_7a41f7a24a_139)
                                value_142 = value_141
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_128, value_130, value_132, value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = value_144
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_146 = local_t2p_l2713_4d73d1a0a8_8
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_147)
                _stmt_stack[-1].append(value_148)
                _roots.operands[0].append(value_148)
                return value_148
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_149)
                return value_149
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_method_19444____14df3d9c1d = False
def fn_resource_0_mjs_t2p_method_19444____14df3d9c1d(state, local_t2p_l2808_bf6e59b581_0, local_t2p_l2809_0debf99127_1, local_t2p_l2810_ed32808df7_2, local_t2p_l2811_8f06773cca_3, local_t2p_l2812_10c0989933_4):
    "Generated function: fn_resource_0_mjs_t2p_method_19444____14df3d9c1d"
    global _linked_fn_resource_0_mjs_t2p_method_19444____14df3d9c1d, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_19444____14df3d9c1d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_19444____14df3d9c1d = True
    with state._heap.frame(state, (local_t2p_l2808_bf6e59b581_0, local_t2p_l2809_0debf99127_1, local_t2p_l2810_ed32808df7_2, local_t2p_l2811_8f06773cca_3, local_t2p_l2812_10c0989933_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_6 = _Vector([], 0)
                                local_t2p_l2813_0e06b263a7_6 = _roots.bind(_Cell(value_6))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_8 = _roots.keep(local_t2p_l2813_0e06b263a7_6)
                                value_9 = _Cell(value_8)
                                _stmt_stack[-1].append(value_9)
                                value_10 = local_t2p_l2812_10c0989933_4.get()
                                _stmt_stack[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell("declarationListeners")
                                _stmt_stack[-1].append(value_12)
                                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_11, value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_9, value_14)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_16 = _roots.keep(local_t2p_l2813_0e06b263a7_6)
                            value_17 = value_16
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l2814_3423e72b97_21 = _roots.bind(_Cell(value_21))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l2814_3423e72b97_21.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(0.0)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_24, value_25)
                        local_t2p_l2815_762c15c3b1_26 = value_26
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_28 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_30 = local_t2p_l2815_762c15c3b1_26
                                            value_31 = value_30 >= 0.0
                                            value_32 = value_31
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_32:
                                            break
                                        try:
                                            def value_33():
                                                nonlocal local_t2p_l2815_762c15c3b1_26
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_34 = local_t2p_l2814_3423e72b97_21.get()
                                                        _stmt_stack[-1].append(value_34)
                                                        value_35 = _Cell(value_34)
                                                        _stmt_stack[-1].append(value_35)
                                                        value_36 = local_t2p_l2815_762c15c3b1_26
                                                        value_37 = _Cell(value_36)
                                                        _stmt_stack[-1].append(value_37)
                                                        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_35, value_37)
                                                        _stmt_stack[-1].append(value_38)
                                                        local_t2p_l2816_2b9d7cce37_38 = value_38
                                                        _roots.scopes[-1].append(local_t2p_l2816_2b9d7cce37_38)
                                                    with _roots.heap.statement_context:
                                                        value_40 = local_t2p_l2816_2b9d7cce37_38
                                                        value_41 = _Cell(value_40)
                                                        _stmt_stack[-1].append(value_41)
                                                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                        _stmt_stack[-1].append(value_42)
                                                        value_43 = _Cell(value_42)
                                                        _stmt_stack[-1].append(value_43)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_44 = _Vector([], 0)
                                                                local_t2p_l2817_95189fc10e_44 = _roots.bind(_Cell(value_44))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_46 = _roots.keep(local_t2p_l2817_95189fc10e_44)
                                                            value_47 = value_46
                                                        value_48 = _Cell(value_47)
                                                        _stmt_stack[-1].append(value_48)
                                                        value_49 = _Cell("fn")
                                                        _stmt_stack[-1].append(value_49)
                                                        value_50 = _Cell(True)
                                                        _stmt_stack[-1].append(value_50)
                                                        value_51 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_41, value_43, value_48, value_49, value_50)
                                                        _stmt_stack[-1].append(value_51)
                                            value_33()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_52():
                                                nonlocal local_t2p_l2815_762c15c3b1_26
                                                _stmt_stack.append([])
                                                try:
                                                    value_53 = local_t2p_l2814_3423e72b97_21.get()
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = _Cell(value_53)
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = local_t2p_l2815_762c15c3b1_26
                                                    value_56 = value_55 + 1.0
                                                    value_57 = _Cell(value_56)
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_54, value_57)
                                                    local_t2p_l2815_762c15c3b1_26 = value_58
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_52()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_29:
                                if value_29.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l2818_1ece93c328_58 = _roots.bind(_Cell(value_29.value))
                                        with _roots.heap.statement_context:
                                            value_60 = None
                                            try:
                                                try:
                                                    def value_62():
                                                        nonlocal local_t2p_l2815_762c15c3b1_26
                                                        with _roots.heap.statement_context:
                                                            value_63 = local_t2p_l2814_3423e72b97_21.get()
                                                            _stmt_stack[-1].append(value_63)
                                                            value_64 = _Cell(value_63)
                                                            _stmt_stack[-1].append(value_64)
                                                            value_65 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_64)
                                                    value_62()
                                                except _Thrown as value_61:
                                                    if value_61.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l2819_d2f4277c5f_65 = _roots.bind(_Cell(value_61.value))
                                                    else:
                                                        raise
                                            except BaseException as value_61:
                                                value_60 = value_61
                                            if not isinstance(value_60, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_60):
                                                        pass
                                                except BaseException as value_61:
                                                    value_60 = value_61
                                            if value_60 is not None:
                                                raise value_60
                                        _stmt_stack.append([])
                                        try:
                                            value_67 = local_t2p_l2818_1ece93c328_58.get()
                                            _stmt_stack[-1].append(value_67)
                                            raise _Thrown("_exception_1aae260824799b", value_67, True)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                else:
                                    raise
                        except BaseException as value_29:
                            value_28 = value_29
                        if not isinstance(value_28, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_28):
                                    _stmt_stack.append([])
                                    try:
                                        value_68 = local_t2p_l2814_3423e72b97_21.get()
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = _Cell(value_68)
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_69)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_29:
                                value_28 = value_29
                        if value_28 is not None:
                            raise value_28
            _stmt_stack.append([])
            try:
                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_71)
                raise _Return(value_71)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_construct_7226____1c16fc417e = False
def fn_resource_0_mjs_t2p_construct_7226____1c16fc417e(state, local_t2p_l2882_d7691964a6_0, local_t2p_l2883_26a18b66a6_1, local_t2p_l2884_5eae0c7da6_2, local_t2p_l2885_8148a133b5_3, local_t2p_l2886_4d7394d300_4, local_t2p_l2887_2942209dab_5):
    "Generated function: fn_resource_0_mjs_t2p_construct_7226____1c16fc417e"
    global _linked_fn_resource_0_mjs_t2p_construct_7226____1c16fc417e, unit_48257737a064
    if not _linked_fn_resource_0_mjs_t2p_construct_7226____1c16fc417e:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        _linked_fn_resource_0_mjs_t2p_construct_7226____1c16fc417e = True
    with state._heap.frame(state, (local_t2p_l2882_d7691964a6_0, local_t2p_l2883_26a18b66a6_1, local_t2p_l2884_5eae0c7da6_2, local_t2p_l2885_8148a133b5_3, local_t2p_l2886_4d7394d300_4, local_t2p_l2887_2942209dab_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2882_d7691964a6_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2883_26a18b66a6_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2884_5eae0c7da6_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2885_8148a133b5_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2887_2942209dab_5.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_48257737a064.fn_resource_0_mjs_t2p_ctor_7226____9d492da4f6(state, value_8, value_10, value_12, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
