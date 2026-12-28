# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_resource_0_mjs_t2p_call_802____63ca366f6c = False
def fn_resource_0_mjs_t2p_call_802____63ca366f6c(state, local_t2p_l129_56603719a4_0, local_t2p_l130_57da4bd172_1, local_t2p_l131_8161343142_2, local_t2p_l132_5f21fb8a24_3, local_t2p_l133_93c8fd8dd5_4, local_t2p_l134_a802cd0be7_5):
    "Generated function: fn_resource_0_mjs_t2p_call_802____63ca366f6c"
    global _linked_fn_resource_0_mjs_t2p_call_802____63ca366f6c, unit_36522bb3f655, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_802____63ca366f6c:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_802____63ca366f6c = True
    with state._heap.frame(state, (local_t2p_l129_56603719a4_0, local_t2p_l130_57da4bd172_1, local_t2p_l131_8161343142_2, local_t2p_l132_5f21fb8a24_3, local_t2p_l133_93c8fd8dd5_4, local_t2p_l134_a802cd0be7_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l129_56603719a4_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l130_57da4bd172_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l131_8161343142_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l133_93c8fd8dd5_4.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l132_5f21fb8a24_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l134_a802cd0be7_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l134_a802cd0be7_5.get()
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
def fn_resource_0_mjs_t2p_call_5399____4d7575059b(state, local_t2p_l515_5a7553e71f_0, local_t2p_l516_ae30b01bc5_1, local_t2p_l517_0d317d136f_2, local_t2p_l518_0660c091ee_3, local_t2p_l519_8cffd8b1b1_4, local_t2p_l520_24a0ed1c81_5):
    "Generated function: fn_resource_0_mjs_t2p_call_5399____4d7575059b"
    global _linked_fn_resource_0_mjs_t2p_call_5399____4d7575059b, unit_8bbb157562b1, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_call_5399____4d7575059b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_call_5399____4d7575059b = True
    with state._heap.frame(state, (local_t2p_l515_5a7553e71f_0, local_t2p_l516_ae30b01bc5_1, local_t2p_l517_0d317d136f_2, local_t2p_l518_0660c091ee_3, local_t2p_l519_8cffd8b1b1_4, local_t2p_l520_24a0ed1c81_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l515_5a7553e71f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l516_ae30b01bc5_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l520_24a0ed1c81_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l517_0d317d136f_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l518_0660c091ee_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l519_8cffd8b1b1_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l520_24a0ed1c81_5.get()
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
def fn_resource_0_mjs_t2p_async_2401_2565_2646__e7e531e4aa(state, local_t2p_l640_85f8367caa_0, local_t2p_l641_85da2fe7a1_1, local_t2p_l642_998f1173c8_2, local_t2p_l643_9b82357b6d_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2565_2646__e7e531e4aa"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2565_2646__e7e531e4aa, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2565_2646__e7e531e4aa:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_2401_2565_2646__e7e531e4aa = True
    with state._heap.frame(state, (local_t2p_l640_85f8367caa_0, local_t2p_l641_85da2fe7a1_1, local_t2p_l642_998f1173c8_2, local_t2p_l643_9b82357b6d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l643_9b82357b6d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l643_9b82357b6d_3.get()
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
def fn_resource_0_mjs_t2p_async_2401_2496_2502__7a39be8b55(state, local_t2p_l682_ba80ab6d2f_0, local_t2p_l683_80b808841d_1, local_t2p_l684_6b13b4dad6_2, local_t2p_l685_bed57af6b0_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2496_2502__7a39be8b55"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2496_2502__7a39be8b55, unit_0f7ae018257e, unit_a28d0c353178, unit_de618a50001c, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2496_2502__7a39be8b55:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_async_2401_2496_2502__7a39be8b55 = True
    with state._heap.frame(state, (local_t2p_l682_ba80ab6d2f_0, local_t2p_l683_80b808841d_1, local_t2p_l684_6b13b4dad6_2, local_t2p_l685_bed57af6b0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l685_bed57af6b0_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:2496:2502:arrayPattern")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l685_bed57af6b0_3.get()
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
                value_15 = local_t2p_l685_bed57af6b0_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l682_ba80ab6d2f_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l683_80b808841d_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l684_6b13b4dad6_2.get()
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
                value_33 = local_t2p_l685_bed57af6b0_3.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l682_ba80ab6d2f_0.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l683_80b808841d_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l684_6b13b4dad6_2.get()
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
def fn_resource_0_mjs_t2p_async_3134_3312_4345__50269c7d94(state, local_t2p_l757_7ae637eae5_0, local_t2p_l758_dbb6fcd482_1, local_t2p_l759_cb36c8a1f3_2, local_t2p_l760_affd952862_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_3134_3312_4345__50269c7d94"
    global _linked_fn_resource_0_mjs_t2p_async_3134_3312_4345__50269c7d94, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_3134_3312_4345__50269c7d94:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_3134_3312_4345__50269c7d94 = True
    with state._heap.frame(state, (local_t2p_l757_7ae637eae5_0, local_t2p_l758_dbb6fcd482_1, local_t2p_l759_cb36c8a1f3_2, local_t2p_l760_affd952862_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l760_affd952862_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l760_affd952862_3.get()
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
def fn_resource_0_mjs_t2p_call_3759____3d667a54f8(state, local_t2p_l818_9c61db4393_0, local_t2p_l819_ac1b72ef0e_1, local_t2p_l820_155c17c366_2, local_t2p_l821_1fd1a58e33_3, local_t2p_l822_2e65f76d5d_4, local_t2p_l823_f61a35aebc_5):
    "Generated function: fn_resource_0_mjs_t2p_call_3759____3d667a54f8"
    global _linked_fn_resource_0_mjs_t2p_call_3759____3d667a54f8, unit_2d3b924127bd
    if not _linked_fn_resource_0_mjs_t2p_call_3759____3d667a54f8:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        _linked_fn_resource_0_mjs_t2p_call_3759____3d667a54f8 = True
    with state._heap.frame(state, (local_t2p_l818_9c61db4393_0, local_t2p_l819_ac1b72ef0e_1, local_t2p_l820_155c17c366_2, local_t2p_l821_1fd1a58e33_3, local_t2p_l822_2e65f76d5d_4, local_t2p_l823_f61a35aebc_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l818_9c61db4393_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l819_ac1b72ef0e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l823_f61a35aebc_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l820_155c17c366_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l821_1fd1a58e33_3.get()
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
def fn_resource_0_mjs_t2p_call_1633____d999431149(state, local_t2p_l1230_61b738fa33_0, local_t2p_l1231_ab187d4a51_1, local_t2p_l1232_a20fc405fc_2, local_t2p_l1233_02930c609c_3):
    "Generated function: fn_resource_0_mjs_t2p_call_1633____d999431149"
    global _linked_fn_resource_0_mjs_t2p_call_1633____d999431149, unit_0f7ae018257e, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_1633____d999431149:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_1633____d999431149 = True
    with state._heap.frame(state, (local_t2p_l1230_61b738fa33_0, local_t2p_l1231_ab187d4a51_1, local_t2p_l1232_a20fc405fc_2, local_t2p_l1233_02930c609c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1233_02930c609c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1230_61b738fa33_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1231_ab187d4a51_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1233_02930c609c_3.get()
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

_linked_fn_resource_0_mjs_t2p_fn_6840____aaea4cda6b = False
def fn_resource_0_mjs_t2p_fn_6840____aaea4cda6b(state, local_t2p_l1242_d079ed5c2a_0, local_t2p_l1243_5b54c06045_1, local_t2p_l1244_e0127f2446_2, local_t2p_l1245_da2743213b_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_6840____aaea4cda6b"
    global _linked_fn_resource_0_mjs_t2p_fn_6840____aaea4cda6b, unit_48257737a064, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_6840____aaea4cda6b:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_6840____aaea4cda6b = True
    with state._heap.frame(state, (local_t2p_l1242_d079ed5c2a_0, local_t2p_l1243_5b54c06045_1, local_t2p_l1244_e0127f2446_2, local_t2p_l1245_da2743213b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("apply")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1246_5287da8115_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1246_5287da8115_7)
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
                value_9 = local_t2p_l1246_5287da8115_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_12)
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
                value_14 = _Cell("module")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l1247_0bd84eebd7_16 = value_16
                _roots.scopes[-1].append(local_t2p_l1247_0bd84eebd7_16)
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
                value_18 = local_t2p_l1247_0bd84eebd7_16
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_21)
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
                value_23 = _Cell("exports")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l1248_b638bb0326_25 = value_25
                _roots.scopes[-1].append(local_t2p_l1248_b638bb0326_25)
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
                value_27 = local_t2p_l1248_b638bb0326_25
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_30)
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
                value_32 = local_t2p_l1246_5287da8115_7
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("apply")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(0.0)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("function apply(){}")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(True)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                def value_39():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_48257737a064.fn_resource_0_mjs_t2p_call_6968____72b630295f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_39()
                    return _Function(unit_48257737a064.fn_resource_0_mjs_t2p_call_6968____72b630295f, invoke, clone, state._function_code(unit_48257737a064.fn_resource_0_mjs_t2p_call_6968____72b630295f), (state, ))
                value_40 = _roots.keep(value_39())
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_34, value_35, value_36, value_37, value_38, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_33, value_43)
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
                value_45 = local_t2p_l1247_0bd84eebd7_16
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_47)
                        local_t2p_l1249_20ebb28f4c_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l1249_20ebb28f4c_47)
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
                        value_49 = local_t2p_l1249_20ebb28f4c_47
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell("exports")
                        _stmt_stack[-1].append(value_51)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_52)
                                local_t2p_l1250_b33f2a40c3_52 = value_52
                                _roots.scopes[-1].append(local_t2p_l1250_b33f2a40c3_52)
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
                            value_54 = local_t2p_l1250_b33f2a40c3_52
                            value_55 = value_54
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_50, value_51, value_56)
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
                    value_58 = local_t2p_l1249_20ebb28f4c_47
                    value_59 = value_58
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_46, value_60)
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
                value_62 = local_t2p_l1248_b638bb0326_25
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l1247_0bd84eebd7_16
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell("exports")
                _stmt_stack[-1].append(value_68)
                value_69 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_67, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_63, value_70)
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
                        value_72 = _Cell("Object")
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(True)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_72, value_73)
                        _stmt_stack[-1].append(value_74)
                        local_t2p_l1251_5e5d7c8318_74 = value_74
                        _roots.scopes[-1].append(local_t2p_l1251_5e5d7c8318_74)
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
                        value_76 = local_t2p_l1251_5e5d7c8318_74
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = "defineProperty"
                        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_78,))
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_77, value_80)
                        _stmt_stack[-1].append(value_81)
                        local_t2p_l1252_ccf57baf2e_81 = value_81
                        _roots.scopes[-1].append(local_t2p_l1252_ccf57baf2e_81)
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
                        value_83 = local_t2p_l1251_5e5d7c8318_74
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l1252_ccf57baf2e_81
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_84, value_86)
                        _stmt_stack[-1].append(value_87)
                        local_t2p_l1253_e44fae6421_87 = value_87
                        _roots.scopes[-1].append(local_t2p_l1253_e44fae6421_87)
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
                    value_89 = local_t2p_l1253_e44fae6421_87
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = local_t2p_l1251_5e5d7c8318_74
                    value_92 = _Cell(value_91)
                    _stmt_stack[-1].append(value_92)
                    value_93 = local_t2p_l1252_ccf57baf2e_81
                    value_94 = _Cell(value_93)
                    _stmt_stack[-1].append(value_94)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_95 = local_t2p_l1248_b638bb0326_25
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell("Symbol")
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell(True)
                            _stmt_stack[-1].append(value_100)
                            value_101 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_99, value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = _Cell("toStringTag")
                            _stmt_stack[-1].append(value_103)
                            value_104 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_102, value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_106 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_106)
                                    local_t2p_l1254_322aa9bc6c_106 = value_106
                                    _roots.scopes[-1].append(local_t2p_l1254_322aa9bc6c_106)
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
                                    value_108 = local_t2p_l1254_322aa9bc6c_106
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell("value")
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = "Module"
                                    value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_111,))
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell(value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_109, value_110, value_113)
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
                                value_115 = local_t2p_l1254_322aa9bc6c_106
                                value_116 = value_115
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = _roots.keep(_Vector([value_98, value_105, value_117], 3))
                            local_t2p_l1255_7c2e749da2_118 = _roots.bind(_Cell(value_118))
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
                        value_120 = _roots.keep(local_t2p_l1255_7c2e749da2_118)
                        value_121 = value_120
                    value_122 = _Cell(value_121)
                    _stmt_stack[-1].append(value_122)
                    value_123 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_90, value_92, value_94, value_122)
                    _stmt_stack[-1].append(value_123)
                    value_124 = value_123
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
                        value_125 = local_t2p_l1248_b638bb0326_25
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126)
                        _stmt_stack[-1].append(value_127)
                        local_t2p_l1256_db7b8302ba_127 = value_127
                        _roots.scopes[-1].append(local_t2p_l1256_db7b8302ba_127)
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
                        value_129 = "apply"
                        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_129,))
                        local_t2p_l1257_e4bec27cc2_130 = value_130
                        _roots.scopes[-1].append(local_t2p_l1257_e4bec27cc2_130)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_132 = local_t2p_l1246_5287da8115_7
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_133)
                            _stmt_stack[-1].append(value_134)
                            local_t2p_l1258_ee2b8dadb8_134 = value_134
                            _roots.scopes[-1].append(local_t2p_l1258_ee2b8dadb8_134)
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
                            value_136 = local_t2p_l1256_db7b8302ba_127
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = local_t2p_l1257_e4bec27cc2_130
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = local_t2p_l1258_ee2b8dadb8_134
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = _Cell(True)
                            _stmt_stack[-1].append(value_142)
                            value_143 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_137, value_139, value_141, value_142)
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
                        value_144 = local_t2p_l1258_ee2b8dadb8_134
                        value_145 = value_144
                    value_146 = _roots.keep(value_145)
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
                value_147 = local_t2p_l1247_0bd84eebd7_16
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell("exports")
                _stmt_stack[-1].append(value_151)
                value_152 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_150, value_151)
                _stmt_stack[-1].append(value_152)
                _roots.operands[0].append(value_152)
                return value_152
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
                value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_153)
                return value_153
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_7047____a821bf5cc2 = False
def fn_resource_0_mjs_t2p_call_7047____a821bf5cc2(state, local_t2p_l1268_099379b84d_0, local_t2p_l1269_3d3f5a42c0_1, local_t2p_l1270_8ea8a6f395_2, local_t2p_l1271_b9456dd8da_3):
    "Generated function: fn_resource_0_mjs_t2p_call_7047____a821bf5cc2"
    global _linked_fn_resource_0_mjs_t2p_call_7047____a821bf5cc2, unit_6f581fc356f0, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_7047____a821bf5cc2:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_7047____a821bf5cc2 = True
    with state._heap.frame(state, (local_t2p_l1268_099379b84d_0, local_t2p_l1269_3d3f5a42c0_1, local_t2p_l1270_8ea8a6f395_2, local_t2p_l1271_b9456dd8da_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1271_b9456dd8da_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1268_099379b84d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1269_3d3f5a42c0_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1271_b9456dd8da_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_6f581fc356f0.fn_resource_0_mjs_t2p_fn_7047____c1154ab5f1(state, value_6, value_8, value_10, value_15)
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

_linked_fn_resource_0_mjs_t2p_fn_7105____d445c7167c = False
def fn_resource_0_mjs_t2p_fn_7105____d445c7167c(state, local_t2p_l1272_9f2f24446b_0, local_t2p_l1273_f9a4ae6046_1, local_t2p_l1274_8901729a71_2, local_t2p_l1275_9115866005_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_7105____d445c7167c"
    global _linked_fn_resource_0_mjs_t2p_fn_7105____d445c7167c, unit_73e301235121, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_7105____d445c7167c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_7105____d445c7167c = True
    with state._heap.frame(state, (local_t2p_l1272_9f2f24446b_0, local_t2p_l1273_f9a4ae6046_1, local_t2p_l1274_8901729a71_2, local_t2p_l1275_9115866005_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1275_9115866005_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    try:
                        value_9 = "./client.react-jsx-runtime.js"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_9,))
                        value_11 = _Cell(value_10)
                        value_12 = _Vector([value_11], 1)
                        local_t2p_l1276_43936b19d9_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l1276_43936b19d9_12)
                    value_15 = value_14
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("require")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_6, value_8, value_16, value_17, value_18)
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

_linked_fn_resource_0_mjs_t2p_fn_7863____7fd07f1564 = False
def fn_resource_0_mjs_t2p_fn_7863____7fd07f1564(state, local_t2p_l1337_2c99b6794c_0, local_t2p_l1338_7ba322e636_1, local_t2p_l1339_d829d05837_2, local_t2p_l1340_856eb1152f_3, local_t2p_l1341_bd7abc058d_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_7863____7fd07f1564"
    global _linked_fn_resource_0_mjs_t2p_fn_7863____7fd07f1564, unit_73e301235121, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_7863____7fd07f1564:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_7863____7fd07f1564 = True
    with state._heap.frame(state, (local_t2p_l1337_2c99b6794c_0, local_t2p_l1338_7ba322e636_1, local_t2p_l1339_d829d05837_2, local_t2p_l1340_856eb1152f_3, local_t2p_l1341_bd7abc058d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("JSON")
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(True)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l1342_ce08cb95c6_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l1342_ce08cb95c6_8)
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
                        value_10 = local_t2p_l1342_ce08cb95c6_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "stringify"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l1343_5f626a2bcc_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l1343_5f626a2bcc_15)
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
                        value_17 = local_t2p_l1342_ce08cb95c6_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l1343_5f626a2bcc_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l1344_a1f778db97_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l1344_a1f778db97_21)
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
                    value_23 = local_t2p_l1344_a1f778db97_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l1342_ce08cb95c6_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l1343_5f626a2bcc_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_29 = local_t2p_l1341_bd7abc058d_4.get()
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell("options")
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_30, value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell("key")
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_33, value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = local_t2p_l1341_bd7abc058d_4.get()
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell("options")
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_38, value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell("id")
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_41, value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _roots.keep(_Vector([value_36, value_44], 2))
                                    local_t2p_l1345_5857ac74f1_45 = _roots.bind(_Cell(value_45))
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
                                value_47 = _roots.keep(local_t2p_l1345_5857ac74f1_45)
                                value_48 = value_47
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _roots.keep(_Vector([value_51], 1))
                            local_t2p_l1346_ad29a86e6d_52 = _roots.bind(_Cell(value_52))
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
                        value_54 = _roots.keep(local_t2p_l1346_ad29a86e6d_52)
                        value_55 = value_54
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_24, value_26, value_28, value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = value_57
                _roots.operands[0].append(value_58)
                return value_58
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
                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_59)
                return value_59
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_10862____949218ec7a = False
def fn_resource_0_mjs_t2p_call_10862____949218ec7a(state, local_t2p_l1629_225115dc4e_0, local_t2p_l1630_53c0918757_1, local_t2p_l1631_2c12d76c13_2, local_t2p_l1632_02766829db_3, local_t2p_l1633_6d1d37446e_4, local_t2p_l1634_7cf79ce4ca_5, local_t2p_l1635_2082b84d04_6):
    "Generated function: fn_resource_0_mjs_t2p_call_10862____949218ec7a"
    global _linked_fn_resource_0_mjs_t2p_call_10862____949218ec7a, unit_4c2ce7d21b60
    if not _linked_fn_resource_0_mjs_t2p_call_10862____949218ec7a:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        _linked_fn_resource_0_mjs_t2p_call_10862____949218ec7a = True
    with state._heap.frame(state, (local_t2p_l1629_225115dc4e_0, local_t2p_l1630_53c0918757_1, local_t2p_l1631_2c12d76c13_2, local_t2p_l1632_02766829db_3, local_t2p_l1633_6d1d37446e_4, local_t2p_l1634_7cf79ce4ca_5, local_t2p_l1635_2082b84d04_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1629_225115dc4e_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1630_53c0918757_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1631_2c12d76c13_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1635_2082b84d04_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1632_02766829db_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1633_6d1d37446e_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_fn_10862____48ab0dc6c2(state, value_9, value_11, value_13, value_15, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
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

_linked_fn_resource_0_mjs_t2p_call_15362____f67e600220 = False
def fn_resource_0_mjs_t2p_call_15362____f67e600220(state, local_t2p_l2109_5d405c40ec_0, local_t2p_l2110_cc7109ba0f_1, local_t2p_l2111_6ade49251f_2, local_t2p_l2112_efb6af0976_3, local_t2p_l2113_72e716c4eb_4):
    "Generated function: fn_resource_0_mjs_t2p_call_15362____f67e600220"
    global _linked_fn_resource_0_mjs_t2p_call_15362____f67e600220, unit_2d3b924127bd, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_15362____f67e600220:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_15362____f67e600220 = True
    with state._heap.frame(state, (local_t2p_l2109_5d405c40ec_0, local_t2p_l2110_cc7109ba0f_1, local_t2p_l2111_6ade49251f_2, local_t2p_l2112_efb6af0976_3, local_t2p_l2113_72e716c4eb_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2109_5d405c40ec_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2110_cc7109ba0f_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2111_6ade49251f_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2112_efb6af0976_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2113_72e716c4eb_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_method_15362____5c42598d8a(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_fn_17097____ec5a3bd2c8 = False
def fn_resource_0_mjs_t2p_fn_17097____ec5a3bd2c8(state, local_t2p_l2291_f043f8c07b_0, local_t2p_l2292_b2ab7afeb7_1, local_t2p_l2293_7ff8aea2ec_2, local_t2p_l2294_fa6268923a_3, local_t2p_l2295_2ec9f2604d_4, local_t2p_l2296_d3d0ec5a00_5, local_t2p_l2297_0ef6dc4434_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_17097____ec5a3bd2c8"
    global _linked_fn_resource_0_mjs_t2p_fn_17097____ec5a3bd2c8, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_17097____ec5a3bd2c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_17097____ec5a3bd2c8 = True
    with state._heap.frame(state, (local_t2p_l2291_f043f8c07b_0, local_t2p_l2292_b2ab7afeb7_1, local_t2p_l2293_7ff8aea2ec_2, local_t2p_l2294_fa6268923a_3, local_t2p_l2295_2ec9f2604d_4, local_t2p_l2296_d3d0ec5a00_5, local_t2p_l2297_0ef6dc4434_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2297_0ef6dc4434_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_382501____b1ccc45502(state, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2298_63e6832a76_10 = _roots.bind(_Cell(value_10))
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
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l2299_4284c996c6_11 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_13 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_15 = local_t2p_l2298_63e6832a76_10.get()
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = _Cell(value_15)
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_17)
                                    value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureGet_383331___e24bfd91e1(state, value_16, value_17)
                                    _stmt_stack[-1].append(value_18)
                                    local_t2p_l2299_4284c996c6_11.value = value_18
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
                            except _Thrown as value_14:
                                if value_14.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l2300_4d77deacbf_18 = _roots.bind(_Cell(value_14.value))
                                        with _roots.heap.statement_context:
                                            value_20 = None
                                            try:
                                                try:
                                                    def value_22():
                                                        with _roots.heap.statement_context:
                                                            value_23 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_25 = local_t2p_l2298_63e6832a76_10.get()
                                                                        _stmt_stack[-1].append(value_25)
                                                                        value_26 = _Cell(value_25)
                                                                        _stmt_stack[-1].append(value_26)
                                                                        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDestructureClose_384590_6099eb8c0e(state, value_26)
                                                                except _Thrown as value_24:
                                                                    if value_24.type_key == "_exception_1aae260824799b":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l2301_c96c311476_27 = _roots.bind(_Cell(value_24.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_24:
                                                                value_23 = value_24
                                                            if not isinstance(value_23, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_23):
                                                                        pass
                                                                except BaseException as value_24:
                                                                    value_23 = value_24
                                                            if value_23 is not None:
                                                                raise value_23
                                                    value_22()
                                                except _Thrown as value_21:
                                                    if value_21.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l2302_1c26a75962_28 = _roots.bind(_Cell(value_21.value))
                                                    else:
                                                        raise
                                            except BaseException as value_21:
                                                value_20 = value_21
                                            if not isinstance(value_20, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_20):
                                                        pass
                                                except BaseException as value_21:
                                                    value_20 = value_21
                                            if value_20 is not None:
                                                raise value_20
                                        _stmt_stack.append([])
                                        try:
                                            value_30 = local_t2p_l2300_4d77deacbf_18.get()
                                            _stmt_stack[-1].append(value_30)
                                            raise _Thrown("_exception_1aae260824799b", value_30, True)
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
                        except BaseException as value_14:
                            value_13 = value_14
                        if not isinstance(value_13, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_13):
                                    pass
                            except BaseException as value_14:
                                value_13 = value_14
                        if value_13 is not None:
                            raise value_13
                    value_31 = local_t2p_l2299_4284c996c6_11.get()
                    _stmt_stack[-1].append(value_31)
                    value_32 = value_31
                local_t2p_l2303_3138060387_32 = value_32
                _roots.scopes[-1].append(local_t2p_l2303_3138060387_32)
            _stmt_stack.append([])
            try:
                value_34 = local_t2p_l2298_63e6832a76_10.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(1.0)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructureFinish_38425_f13c72fc65(state, value_35, value_36)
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
                value_38 = _Cell("node")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(False)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                local_t2p_l2304_d2981250c3_40 = value_40
                _roots.scopes[-1].append(local_t2p_l2304_d2981250c3_40)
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
                value_42 = local_t2p_l2304_d2981250c3_40
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l2292_b2ab7afeb7_1.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l2303_3138060387_32
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell("Set")
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(True)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_52, value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_56 = local_t2p_l2293_7ff8aea2ec_2.get()
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _Cell(value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = _roots.keep(_Vector([value_59], 1))
                                        local_t2p_l2305_2b7feb29ae_60 = _roots.bind(_Cell(value_60))
                                    value_62 = _roots.keep(local_t2p_l2305_2b7feb29ae_60)
                                    value_63 = value_62
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = _roots.keep(_Vector([value_66], 1))
                                local_t2p_l2306_b959f12cc5_67 = _roots.bind(_Cell(value_67))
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
                            value_69 = _roots.keep(local_t2p_l2306_b959f12cc5_67)
                            value_70 = value_69
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_55, value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _roots.keep(_Vector([value_51, value_73], 2))
                        local_t2p_l2307_84702502d9_74 = _roots.bind(_Cell(value_74))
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
                    value_76 = _roots.keep(local_t2p_l2307_84702502d9_74)
                    value_77 = value_76
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell("buildSlot")
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(True)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_47, value_49, value_78, value_79, value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_43, value_82)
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
                value_84 = local_t2p_l2304_d2981250c3_40
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                with _roots.heap.scope_context:
                    try:
                        value_88 = 0.0
                        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_88,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_90)
                    value_91 = value_90
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_87, value_92)
                value_94 = value_93
                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_94,))
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_96)
                if value_97:
                    with _roots.heap.scope_context:
                        try:
                            value_99 = _Vector([], 0)
                            local_t2p_l2308_5d6e7580c6_99 = _roots.bind(_Cell(value_99))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_101 = _roots.keep(local_t2p_l2308_5d6e7580c6_99)
                        value_102 = value_101
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    value_104 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_103)
                    _stmt_stack[-1].append(value_104)
                    value_98 = value_104
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_105 = local_t2p_l2304_d2981250c3_40
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = _roots.keep(_Vector([value_108], 1))
                            local_t2p_l2309_38f76ef0db_109 = _roots.bind(_Cell(value_109))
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
                        value_111 = _roots.keep(local_t2p_l2309_38f76ef0db_109)
                        value_112 = value_111
                    value_113 = _Cell(value_112)
                    _stmt_stack[-1].append(value_113)
                    value_114 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_113)
                    _stmt_stack[-1].append(value_114)
                    value_98 = value_114
                raise _Return(value_98)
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
                value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_115)
                raise _Return(value_115)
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

_linked_fn_resource_0_mjs_t2p_method_19460____8d0a33de05 = False
def fn_resource_0_mjs_t2p_method_19460____8d0a33de05(state, local_t2p_l2775_f58ca8aef3_0, local_t2p_l2776_5b73c7619d_1, local_t2p_l2777_fe9804094c_2, local_t2p_l2778_f72c3ae2ed_3, local_t2p_l2779_f1688a00a4_4):
    "Generated function: fn_resource_0_mjs_t2p_method_19460____8d0a33de05"
    global _linked_fn_resource_0_mjs_t2p_method_19460____8d0a33de05, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_19460____8d0a33de05:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_19460____8d0a33de05 = True
    with state._heap.frame(state, (local_t2p_l2775_f58ca8aef3_0, local_t2p_l2776_5b73c7619d_1, local_t2p_l2777_fe9804094c_2, local_t2p_l2778_f72c3ae2ed_3, local_t2p_l2779_f1688a00a4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("rec")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2780_f94fce7664_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2780_f94fce7664_8)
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
                value_10 = local_t2p_l2780_f94fce7664_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l2778_f72c3ae2ed_3.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("records")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l2781_9e59dacc4d_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l2781_9e59dacc4d_15)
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
                        value_17 = local_t2p_l2781_9e59dacc4d_15
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = "get"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_18, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l2782_f8b153b9a7_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l2782_f8b153b9a7_22)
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
                        value_24 = local_t2p_l2781_9e59dacc4d_15
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l2782_f8b153b9a7_22
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_25, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l2783_ca3cacd1eb_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l2783_ca3cacd1eb_28)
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
                    value_30 = local_t2p_l2783_ca3cacd1eb_28
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l2781_9e59dacc4d_15
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l2782_f8b153b9a7_22
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        try:
                            value_36 = local_t2p_l2779_f1688a00a4_4.get()
                            value_37 = _Cell(value_36)
                            value_38 = _Vector([value_37], 1)
                            local_t2p_l2784_ded9404392_38 = _roots.bind(_Cell(value_38))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l2784_ded9404392_38)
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
                value_47 = local_t2p_l2780_f94fce7664_8
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_50)
                value_52 = not (value_51)
                value_53 = value_52
                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_53,))
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_55)
                if value_56:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_57)
                                            local_t2p_l2785_fac439e9ff_57 = value_57
                                            _roots.scopes[-1].append(local_t2p_l2785_fac439e9ff_57)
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
                                            value_59 = local_t2p_l2785_fac439e9ff_57
                                            value_60 = _Cell(value_59)
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = _Cell("spec")
                                            _stmt_stack[-1].append(value_61)
                                            def value_62():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_63 = 0.0
                                                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_63,))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                    _stmt_stack[-1].append(value_65)
                                                    value_66 = value_65
                                                return value_66
                                            value_67 = _roots.keep(value_62())
                                            value_68 = _Cell(value_67)
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_60, value_61, value_68)
                                        with _roots.heap.statement_context:
                                            value_70 = local_t2p_l2785_fac439e9ff_57
                                            value_71 = _Cell(value_70)
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = _Cell("declaredBy")
                                            _stmt_stack[-1].append(value_72)
                                            def value_73():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_74 = 0.0
                                                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_74,))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                    _stmt_stack[-1].append(value_76)
                                                    value_77 = value_76
                                                return value_77
                                            value_78 = _roots.keep(value_73())
                                            value_79 = _Cell(value_78)
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_71, value_72, value_79)
                                        with _roots.heap.statement_context:
                                            value_81 = local_t2p_l2785_fac439e9ff_57
                                            value_82 = _Cell(value_81)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = _Cell("parent")
                                            _stmt_stack[-1].append(value_83)
                                            def value_84():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_85 = 0.0
                                                        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_85,))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                    _stmt_stack[-1].append(value_87)
                                                    value_88 = value_87
                                                return value_88
                                            value_89 = _roots.keep(value_84())
                                            value_90 = _Cell(value_89)
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_82, value_83, value_90)
                                        _stmt_stack.append([])
                                        try:
                                            value_92 = local_t2p_l2785_fac439e9ff_57
                                            value_93 = _Cell(value_92)
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = _Cell("declarationEpoch")
                                            _stmt_stack[-1].append(value_94)
                                            value_95 = 0.0
                                            value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_95,))
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = _Cell(value_96)
                                            _stmt_stack[-1].append(value_97)
                                            value_98 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_93, value_94, value_97)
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
                                            value_99 = local_t2p_l2785_fac439e9ff_57
                                            value_100 = _Cell(value_99)
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = _Cell("entries")
                                            _stmt_stack[-1].append(value_101)
                                            value_102 = local_t2p_l2776_5b73c7619d_1.get()
                                            _stmt_stack[-1].append(value_102)
                                            value_103 = _Cell(value_102)
                                            _stmt_stack[-1].append(value_103)
                                            value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103)
                                            _stmt_stack[-1].append(value_104)
                                            value_105 = _Cell(value_104)
                                            _stmt_stack[-1].append(value_105)
                                            value_106 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_100, value_101, value_105)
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
                                            value_107 = local_t2p_l2785_fac439e9ff_57
                                            value_108 = _Cell(value_107)
                                            _stmt_stack[-1].append(value_108)
                                            value_109 = _Cell("version")
                                            _stmt_stack[-1].append(value_109)
                                            value_110 = 0.0
                                            value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_110,))
                                            _stmt_stack[-1].append(value_111)
                                            value_112 = _Cell(value_111)
                                            _stmt_stack[-1].append(value_112)
                                            value_113 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_108, value_109, value_112)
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
                                            value_114 = local_t2p_l2785_fac439e9ff_57
                                            value_115 = _Cell(value_114)
                                            _stmt_stack[-1].append(value_115)
                                            value_116 = _Cell("listeners")
                                            _stmt_stack[-1].append(value_116)
                                            value_117 = _Cell("Set")
                                            _stmt_stack[-1].append(value_117)
                                            value_118 = _Cell(True)
                                            _stmt_stack[-1].append(value_118)
                                            value_119 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_117, value_118)
                                            _stmt_stack[-1].append(value_119)
                                            value_120 = _Cell(value_119)
                                            _stmt_stack[-1].append(value_120)
                                            def value_121():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_122 = _Vector([], 0)
                                                        local_t2p_l2786_55dffeaa26_122 = _roots.bind(_Cell(value_122))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_124 = _roots.keep(local_t2p_l2786_55dffeaa26_122)
                                                    value_125 = value_124
                                                return value_125
                                            value_126 = _roots.keep(value_121())
                                            value_127 = _Cell(value_126)
                                            _stmt_stack[-1].append(value_127)
                                            value_128 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_120, value_127)
                                            _stmt_stack[-1].append(value_128)
                                            value_129 = _Cell(value_128)
                                            _stmt_stack[-1].append(value_129)
                                            value_130 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_115, value_116, value_129)
                                        with _roots.heap.statement_context:
                                            value_131 = local_t2p_l2785_fac439e9ff_57
                                            value_132 = _Cell(value_131)
                                            _stmt_stack[-1].append(value_132)
                                            value_133 = _Cell("declarationListeners")
                                            _stmt_stack[-1].append(value_133)
                                            value_134 = _Cell("Set")
                                            _stmt_stack[-1].append(value_134)
                                            value_135 = _Cell(True)
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_134, value_135)
                                            _stmt_stack[-1].append(value_136)
                                            value_137 = _Cell(value_136)
                                            _stmt_stack[-1].append(value_137)
                                            def value_138():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_139 = _Vector([], 0)
                                                        local_t2p_l2787_f079a6e465_139 = _roots.bind(_Cell(value_139))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_141 = _roots.keep(local_t2p_l2787_f079a6e465_139)
                                                    value_142 = value_141
                                                return value_142
                                            value_143 = _roots.keep(value_138())
                                            value_144 = _Cell(value_143)
                                            _stmt_stack[-1].append(value_144)
                                            value_145 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_137, value_144)
                                            _stmt_stack[-1].append(value_145)
                                            value_146 = _Cell(value_145)
                                            _stmt_stack[-1].append(value_146)
                                            value_147 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_132, value_133, value_146)
                                        value_148 = local_t2p_l2785_fac439e9ff_57
                                        value_149 = value_148
                                    local_t2p_l2788_78c6117885_149 = value_149
                                    _roots.scopes[-1].append(local_t2p_l2788_78c6117885_149)
                                _stmt_stack.append([])
                                try:
                                    value_151 = local_t2p_l2780_f94fce7664_8
                                    value_152 = _Cell(value_151)
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = local_t2p_l2788_78c6117885_149
                                    value_154 = _Cell(value_153)
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_152, value_154)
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
                                value_156 = local_t2p_l2788_78c6117885_149
                                value_157 = value_156
                            value_158 = _roots.keep(value_157)
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_159 = local_t2p_l2778_f72c3ae2ed_3.get()
                                _stmt_stack[-1].append(value_159)
                                value_160 = _Cell(value_159)
                                _stmt_stack[-1].append(value_160)
                                value_161 = _Cell("records")
                                _stmt_stack[-1].append(value_161)
                                value_162 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_160, value_161)
                                _stmt_stack[-1].append(value_162)
                                local_t2p_l2789_79f1c14a75_162 = value_162
                                _roots.scopes[-1].append(local_t2p_l2789_79f1c14a75_162)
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
                                value_164 = local_t2p_l2789_79f1c14a75_162
                                value_165 = _Cell(value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = "set"
                                value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_166,))
                                _stmt_stack[-1].append(value_167)
                                value_168 = _Cell(value_167)
                                _stmt_stack[-1].append(value_168)
                                value_169 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_165, value_168)
                                _stmt_stack[-1].append(value_169)
                                local_t2p_l2790_2097b847f2_169 = value_169
                                _roots.scopes[-1].append(local_t2p_l2790_2097b847f2_169)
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
                                value_171 = local_t2p_l2789_79f1c14a75_162
                                value_172 = _Cell(value_171)
                                _stmt_stack[-1].append(value_172)
                                value_173 = local_t2p_l2790_2097b847f2_169
                                value_174 = _Cell(value_173)
                                _stmt_stack[-1].append(value_174)
                                value_175 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_172, value_174)
                                _stmt_stack[-1].append(value_175)
                                local_t2p_l2791_6cf931f913_175 = value_175
                                _roots.scopes[-1].append(local_t2p_l2791_6cf931f913_175)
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
                            value_177 = local_t2p_l2791_6cf931f913_175
                            value_178 = _Cell(value_177)
                            _stmt_stack[-1].append(value_178)
                            value_179 = local_t2p_l2789_79f1c14a75_162
                            value_180 = _Cell(value_179)
                            _stmt_stack[-1].append(value_180)
                            value_181 = local_t2p_l2790_2097b847f2_169
                            value_182 = _Cell(value_181)
                            _stmt_stack[-1].append(value_182)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_183 = local_t2p_l2779_f1688a00a4_4.get()
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = _Cell(value_183)
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = local_t2p_l2780_f94fce7664_8
                                    value_186 = _Cell(value_185)
                                    _stmt_stack[-1].append(value_186)
                                    value_187 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_186)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = _Cell(value_187)
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = _roots.keep(_Vector([value_184, value_188], 2))
                                    local_t2p_l2792_6d9003f2f5_189 = _roots.bind(_Cell(value_189))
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
                                value_191 = _roots.keep(local_t2p_l2792_6d9003f2f5_189)
                                value_192 = value_191
                            value_193 = _Cell(value_192)
                            _stmt_stack[-1].append(value_193)
                            value_194 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_178, value_180, value_182, value_193)
                            _stmt_stack[-1].append(value_194)
                            value_195 = value_194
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
                value_196 = local_t2p_l2780_f94fce7664_8
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_197)
                _stmt_stack[-1].append(value_198)
                _roots.operands[0].append(value_198)
                return value_198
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
                value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_199)
                return value_199
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_20178____9c0d8f9034 = False
def fn_resource_0_mjs_t2p_call_20178____9c0d8f9034(state, local_t2p_l2910_a4bd44e68c_0, local_t2p_l2911_f55669b6bb_1, local_t2p_l2912_b36d9dfdb2_2, local_t2p_l2913_c9cf728e16_3, local_t2p_l2914_77a2e458a7_4):
    "Generated function: fn_resource_0_mjs_t2p_call_20178____9c0d8f9034"
    global _linked_fn_resource_0_mjs_t2p_call_20178____9c0d8f9034, unit_891d62c5f64a, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_20178____9c0d8f9034:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_20178____9c0d8f9034 = True
    with state._heap.frame(state, (local_t2p_l2910_a4bd44e68c_0, local_t2p_l2911_f55669b6bb_1, local_t2p_l2912_b36d9dfdb2_2, local_t2p_l2913_c9cf728e16_3, local_t2p_l2914_77a2e458a7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2910_a4bd44e68c_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2911_f55669b6bb_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2912_b36d9dfdb2_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2913_c9cf728e16_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2914_77a2e458a7_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_891d62c5f64a.fn_resource_0_mjs_t2p_method_20178____ccc75cd6c4(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_resource_0_mjs_t2p_fn_7432____f459a228dc = False
def fn_resource_0_mjs_t2p_fn_7432____f459a228dc(state, local_t2p_l2984_cbe4bb373e_0, local_t2p_l2985_684f23c99a_1, local_t2p_l2986_928f54bfa2_2, local_t2p_l2987_500d4e8520_3, local_t2p_l2988_e06f566516_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_7432____f459a228dc"
    global _linked_fn_resource_0_mjs_t2p_fn_7432____f459a228dc, unit_36522bb3f655, unit_48257737a064, unit_4c2ce7d21b60, unit_51fda80c043a, unit_6f581fc356f0, unit_73e301235121, unit_891d62c5f64a, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ad0ba3e4a0c1, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_7432____f459a228dc:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_7432____f459a228dc = True
    with state._heap.frame(state, (local_t2p_l2984_cbe4bb373e_0, local_t2p_l2985_684f23c99a_1, local_t2p_l2986_928f54bfa2_2, local_t2p_l2987_500d4e8520_3, local_t2p_l2988_e06f566516_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("standardHookPropName")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l2989_ac45644fe9_8 = value_8
                _roots.scopes[-1].append(local_t2p_l2989_ac45644fe9_8)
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
                value_10 = local_t2p_l2989_ac45644fe9_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_13)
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
                value_15 = _Cell("resolveSlotLabel")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l2990_f665050296_17 = value_17
                _roots.scopes[-1].append(local_t2p_l2990_f665050296_17)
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
                value_19 = local_t2p_l2990_f665050296_17
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_22)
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
                value_24 = _Cell("hocCell")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l2991_8388de3926_26 = value_26
                _roots.scopes[-1].append(local_t2p_l2991_8388de3926_26)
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
                value_28 = local_t2p_l2991_8388de3926_26
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_31)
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
                value_33 = _Cell("apply")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(True)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                local_t2p_l2992_3109e5909f_35 = value_35
                _roots.scopes[-1].append(local_t2p_l2992_3109e5909f_35)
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
                value_37 = local_t2p_l2992_3109e5909f_35
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_38, value_40)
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
                value_42 = _Cell("module")
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(True)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_42, value_43)
                _stmt_stack[-1].append(value_44)
                local_t2p_l2993_e5cea47005_44 = value_44
                _roots.scopes[-1].append(local_t2p_l2993_e5cea47005_44)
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
                value_46 = local_t2p_l2993_e5cea47005_44
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_47, value_49)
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
                value_51 = _Cell("exports")
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(True)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_51, value_52)
                _stmt_stack[-1].append(value_53)
                local_t2p_l2994_cd3209d387_53 = value_53
                _roots.scopes[-1].append(local_t2p_l2994_cd3209d387_53)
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
                value_55 = local_t2p_l2994_cd3209d387_53
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_56, value_58)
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
                value_60 = _Cell("StaleAuthorizationError")
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(True)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_60, value_61)
                _stmt_stack[-1].append(value_62)
                local_t2p_l2995_862335a8ef_62 = value_62
                _roots.scopes[-1].append(local_t2p_l2995_862335a8ef_62)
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
                value_64 = local_t2p_l2995_862335a8ef_62
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_65, value_67)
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
                value_69 = _Cell("SlotOwnershipError")
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(True)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_69, value_70)
                _stmt_stack[-1].append(value_71)
                local_t2p_l2996_476de69057_71 = value_71
                _roots.scopes[-1].append(local_t2p_l2996_476de69057_71)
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
                value_73 = local_t2p_l2996_476de69057_71
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_74, value_76)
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
                value_78 = _Cell("NO_ENTRIES")
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(False)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_78, value_79)
                _stmt_stack[-1].append(value_80)
                local_t2p_l2997_9edd02748a_80 = value_80
                _roots.scopes[-1].append(local_t2p_l2997_9edd02748a_80)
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
                value_82 = _Cell("SlotCore")
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(True)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_82, value_83)
                _stmt_stack[-1].append(value_84)
                local_t2p_l2998_84fcc5a97f_84 = value_84
                _roots.scopes[-1].append(local_t2p_l2998_84fcc5a97f_84)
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
                value_86 = local_t2p_l2998_84fcc5a97f_84
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_87, value_89)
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
                value_91 = local_t2p_l2989_ac45644fe9_8
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell("standardHookPropName")
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(1.0)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell("function standardHookPropName(name){return`use${name[0]?.toUpperCase()??``}${name.slice(1)}`}")
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(True)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(True)
                _stmt_stack[-1].append(value_97)
                def value_98():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_7560____39edd68bfc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_98()
                    return _Function(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_7560____39edd68bfc, invoke, clone, state._function_code(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_7560____39edd68bfc), (state, ))
                value_99 = _roots.keep(value_98())
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_93, value_94, value_95, value_96, value_97, value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_92, value_102)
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
                value_104 = local_t2p_l2990_f665050296_17
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell("resolveSlotLabel")
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(1.0)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell("function resolveSlotLabel(label){return typeof label===`function`?label():label}")
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(True)
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(True)
                _stmt_stack[-1].append(value_110)
                def value_111():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_7748____6c3a58af74(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_111()
                    return _Function(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_7748____6c3a58af74, invoke, clone, state._function_code(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_7748____6c3a58af74), (state, ))
                value_112 = _roots.keep(value_111())
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_106, value_107, value_108, value_109, value_110, value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_105, value_115)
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
                value_117 = local_t2p_l2991_8388de3926_26
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell("hocCell")
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(1.0)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell("function hocCell(entry){return JSON.stringify([entry.options.key,entry.options.id])}")
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(True)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(True)
                _stmt_stack[-1].append(value_123)
                def value_124():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_36522bb3f655.fn_resource_0_mjs_t2p_call_7863____8174a5ddde(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_124()
                    return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_7863____8174a5ddde, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_7863____8174a5ddde), (state, ))
                value_125 = _roots.keep(value_124())
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_119, value_120, value_121, value_122, value_123, value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_118, value_128)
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
                value_130 = local_t2p_l2992_3109e5909f_35
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell("apply")
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(0.0)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell("function apply(){}")
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(True)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(True)
                _stmt_stack[-1].append(value_136)
                def value_137():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_20396____0ea62710e4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_137()
                    return _Function(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_20396____0ea62710e4, invoke, clone, state._function_code(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_20396____0ea62710e4), (state, ))
                value_138 = _roots.keep(value_137())
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_132, value_133, value_134, value_135, value_136, value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_131, value_141)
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
                value_143 = local_t2p_l2993_e5cea47005_44
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_145 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_145)
                        local_t2p_l2999_1add79faf1_145 = value_145
                        _roots.scopes[-1].append(local_t2p_l2999_1add79faf1_145)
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
                        value_147 = local_t2p_l2999_1add79faf1_145
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell("exports")
                        _stmt_stack[-1].append(value_149)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_150 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_150)
                                local_t2p_l3000_0369104f6f_150 = value_150
                                _roots.scopes[-1].append(local_t2p_l3000_0369104f6f_150)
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
                            value_152 = local_t2p_l3000_0369104f6f_150
                            value_153 = value_152
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_148, value_149, value_154)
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
                    value_156 = local_t2p_l2999_1add79faf1_145
                    value_157 = value_156
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_144, value_158)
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
                value_160 = local_t2p_l2994_cd3209d387_53
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = local_t2p_l2993_e5cea47005_44
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell("exports")
                _stmt_stack[-1].append(value_166)
                value_167 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_165, value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_161, value_168)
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
                        value_170 = _Cell("Object")
                        _stmt_stack[-1].append(value_170)
                        value_171 = _Cell(True)
                        _stmt_stack[-1].append(value_171)
                        value_172 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_170, value_171)
                        _stmt_stack[-1].append(value_172)
                        local_t2p_l3001_4271ffbde1_172 = value_172
                        _roots.scopes[-1].append(local_t2p_l3001_4271ffbde1_172)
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
                        value_174 = local_t2p_l3001_4271ffbde1_172
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = "defineProperty"
                        value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_176,))
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_175, value_178)
                        _stmt_stack[-1].append(value_179)
                        local_t2p_l3002_91894a82a2_179 = value_179
                        _roots.scopes[-1].append(local_t2p_l3002_91894a82a2_179)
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
                        value_181 = local_t2p_l3001_4271ffbde1_172
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = local_t2p_l3002_91894a82a2_179
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_182, value_184)
                        _stmt_stack[-1].append(value_185)
                        local_t2p_l3003_bab5fb34ad_185 = value_185
                        _roots.scopes[-1].append(local_t2p_l3003_bab5fb34ad_185)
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
                    value_187 = local_t2p_l3003_bab5fb34ad_185
                    value_188 = _Cell(value_187)
                    _stmt_stack[-1].append(value_188)
                    value_189 = local_t2p_l3001_4271ffbde1_172
                    value_190 = _Cell(value_189)
                    _stmt_stack[-1].append(value_190)
                    value_191 = local_t2p_l3002_91894a82a2_179
                    value_192 = _Cell(value_191)
                    _stmt_stack[-1].append(value_192)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_193 = local_t2p_l2994_cd3209d387_53
                            value_194 = _Cell(value_193)
                            _stmt_stack[-1].append(value_194)
                            value_195 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_194)
                            _stmt_stack[-1].append(value_195)
                            value_196 = _Cell(value_195)
                            _stmt_stack[-1].append(value_196)
                            value_197 = _Cell("Symbol")
                            _stmt_stack[-1].append(value_197)
                            value_198 = _Cell(True)
                            _stmt_stack[-1].append(value_198)
                            value_199 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_197, value_198)
                            _stmt_stack[-1].append(value_199)
                            value_200 = _Cell(value_199)
                            _stmt_stack[-1].append(value_200)
                            value_201 = _Cell("toStringTag")
                            _stmt_stack[-1].append(value_201)
                            value_202 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_200, value_201)
                            _stmt_stack[-1].append(value_202)
                            value_203 = _Cell(value_202)
                            _stmt_stack[-1].append(value_203)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_204 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_204)
                                    local_t2p_l3004_fceeff3972_204 = value_204
                                    _roots.scopes[-1].append(local_t2p_l3004_fceeff3972_204)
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
                                    value_206 = local_t2p_l3004_fceeff3972_204
                                    value_207 = _Cell(value_206)
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = _Cell("value")
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = "Module"
                                    value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_209,))
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = _Cell(value_210)
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_207, value_208, value_211)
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
                                value_213 = local_t2p_l3004_fceeff3972_204
                                value_214 = value_213
                            value_215 = _Cell(value_214)
                            _stmt_stack[-1].append(value_215)
                            value_216 = _roots.keep(_Vector([value_196, value_203, value_215], 3))
                            local_t2p_l3005_9c00d9758b_216 = _roots.bind(_Cell(value_216))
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
                        value_218 = _roots.keep(local_t2p_l3005_9c00d9758b_216)
                        value_219 = value_218
                    value_220 = _Cell(value_219)
                    _stmt_stack[-1].append(value_220)
                    value_221 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_188, value_190, value_192, value_220)
                    _stmt_stack[-1].append(value_221)
                    value_222 = value_221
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
                value_223 = local_t2p_l2995_862335a8ef_62
                value_224 = _Cell(value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = unit_6f581fc356f0.fn_resource_0_mjs_t2p_class_expression_7681_1276875a82(state)
                _stmt_stack[-1].append(value_225)
                value_226 = _Cell(value_225)
                _stmt_stack[-1].append(value_226)
                value_227 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_224, value_226)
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
                value_228 = local_t2p_l2996_476de69057_71
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                value_230 = unit_48257737a064.fn_resource_0_mjs_t2p_class_expression_7726_20cd603f92(state)
                _stmt_stack[-1].append(value_230)
                value_231 = _Cell(value_230)
                _stmt_stack[-1].append(value_231)
                value_232 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_229, value_231)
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
                value_233 = local_t2p_l2997_9edd02748a_80
                value_234 = _Cell(value_233)
                _stmt_stack[-1].append(value_234)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_235 = _Cell("Object")
                        _stmt_stack[-1].append(value_235)
                        value_236 = _Cell(True)
                        _stmt_stack[-1].append(value_236)
                        value_237 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_235, value_236)
                        _stmt_stack[-1].append(value_237)
                        local_t2p_l3006_1fb9c51a75_237 = value_237
                        _roots.scopes[-1].append(local_t2p_l3006_1fb9c51a75_237)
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
                        value_239 = local_t2p_l3006_1fb9c51a75_237
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        value_241 = "freeze"
                        value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_241,))
                        _stmt_stack[-1].append(value_242)
                        value_243 = _Cell(value_242)
                        _stmt_stack[-1].append(value_243)
                        value_244 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_240, value_243)
                        _stmt_stack[-1].append(value_244)
                        local_t2p_l3007_ea8d16d77c_244 = value_244
                        _roots.scopes[-1].append(local_t2p_l3007_ea8d16d77c_244)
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
                        value_246 = local_t2p_l3006_1fb9c51a75_237
                        value_247 = _Cell(value_246)
                        _stmt_stack[-1].append(value_247)
                        value_248 = local_t2p_l3007_ea8d16d77c_244
                        value_249 = _Cell(value_248)
                        _stmt_stack[-1].append(value_249)
                        value_250 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_247, value_249)
                        _stmt_stack[-1].append(value_250)
                        local_t2p_l3008_50fe057c14_250 = value_250
                        _roots.scopes[-1].append(local_t2p_l3008_50fe057c14_250)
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
                    value_252 = local_t2p_l3008_50fe057c14_250
                    value_253 = _Cell(value_252)
                    _stmt_stack[-1].append(value_253)
                    value_254 = local_t2p_l3006_1fb9c51a75_237
                    value_255 = _Cell(value_254)
                    _stmt_stack[-1].append(value_255)
                    value_256 = local_t2p_l3007_ea8d16d77c_244
                    value_257 = _Cell(value_256)
                    _stmt_stack[-1].append(value_257)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_258 = _Vector([], 0)
                                    local_t2p_l3009_cb549b8a5f_258 = _roots.bind(_Cell(value_258))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_260 = _roots.keep(local_t2p_l3009_cb549b8a5f_258)
                                value_261 = value_260
                            value_262 = _Cell(value_261)
                            _stmt_stack[-1].append(value_262)
                            value_263 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_262)
                            _stmt_stack[-1].append(value_263)
                            value_264 = _Cell(value_263)
                            _stmt_stack[-1].append(value_264)
                            value_265 = _roots.keep(_Vector([value_264], 1))
                            local_t2p_l3010_fc6055190d_265 = _roots.bind(_Cell(value_265))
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
                        value_267 = _roots.keep(local_t2p_l3010_fc6055190d_265)
                        value_268 = value_267
                    value_269 = _Cell(value_268)
                    _stmt_stack[-1].append(value_269)
                    value_270 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_253, value_255, value_257, value_269)
                    _stmt_stack[-1].append(value_270)
                    value_271 = value_270
                value_272 = _Cell(value_271)
                _stmt_stack[-1].append(value_272)
                value_273 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_234, value_272)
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
                value_274 = local_t2p_l2998_84fcc5a97f_84
                value_275 = _Cell(value_274)
                _stmt_stack[-1].append(value_275)
                value_276 = local_t2p_l2997_9edd02748a_80
                value_277 = _Cell(value_276)
                _stmt_stack[-1].append(value_277)
                value_278 = local_t2p_l2991_8388de3926_26
                value_279 = _Cell(value_278)
                _stmt_stack[-1].append(value_279)
                value_280 = unit_6f581fc356f0.fn_resource_0_mjs_t2p_class_expression_7960_be9baeb138(state, value_277, value_279)
                _stmt_stack[-1].append(value_280)
                value_281 = _Cell(value_280)
                _stmt_stack[-1].append(value_281)
                value_282 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_275, value_281)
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
                        value_283 = local_t2p_l2994_cd3209d387_53
                        value_284 = _Cell(value_283)
                        _stmt_stack[-1].append(value_284)
                        value_285 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_284)
                        _stmt_stack[-1].append(value_285)
                        local_t2p_l3011_99f9ac30b2_285 = value_285
                        _roots.scopes[-1].append(local_t2p_l3011_99f9ac30b2_285)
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
                        value_287 = "SlotCore"
                        value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_287,))
                        local_t2p_l3012_3c7a8a014d_288 = value_288
                        _roots.scopes[-1].append(local_t2p_l3012_3c7a8a014d_288)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_290 = local_t2p_l2998_84fcc5a97f_84
                            value_291 = _Cell(value_290)
                            _stmt_stack[-1].append(value_291)
                            value_292 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_291)
                            _stmt_stack[-1].append(value_292)
                            local_t2p_l3013_f9a436be0f_292 = value_292
                            _roots.scopes[-1].append(local_t2p_l3013_f9a436be0f_292)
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
                            value_294 = local_t2p_l3011_99f9ac30b2_285
                            value_295 = _Cell(value_294)
                            _stmt_stack[-1].append(value_295)
                            value_296 = local_t2p_l3012_3c7a8a014d_288
                            value_297 = _Cell(value_296)
                            _stmt_stack[-1].append(value_297)
                            value_298 = local_t2p_l3013_f9a436be0f_292
                            value_299 = _Cell(value_298)
                            _stmt_stack[-1].append(value_299)
                            value_300 = _Cell(True)
                            _stmt_stack[-1].append(value_300)
                            value_301 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_295, value_297, value_299, value_300)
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
                        value_302 = local_t2p_l3013_f9a436be0f_292
                        value_303 = value_302
                    value_304 = _roots.keep(value_303)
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
                        value_305 = local_t2p_l2994_cd3209d387_53
                        value_306 = _Cell(value_305)
                        _stmt_stack[-1].append(value_306)
                        value_307 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_306)
                        _stmt_stack[-1].append(value_307)
                        local_t2p_l3014_68ab9c2383_307 = value_307
                        _roots.scopes[-1].append(local_t2p_l3014_68ab9c2383_307)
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
                        value_309 = "SlotOwnershipError"
                        value_310 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_309,))
                        local_t2p_l3015_81ef16eec8_310 = value_310
                        _roots.scopes[-1].append(local_t2p_l3015_81ef16eec8_310)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_312 = local_t2p_l2996_476de69057_71
                            value_313 = _Cell(value_312)
                            _stmt_stack[-1].append(value_313)
                            value_314 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_313)
                            _stmt_stack[-1].append(value_314)
                            local_t2p_l3016_aaf11c3d60_314 = value_314
                            _roots.scopes[-1].append(local_t2p_l3016_aaf11c3d60_314)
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
                            value_316 = local_t2p_l3014_68ab9c2383_307
                            value_317 = _Cell(value_316)
                            _stmt_stack[-1].append(value_317)
                            value_318 = local_t2p_l3015_81ef16eec8_310
                            value_319 = _Cell(value_318)
                            _stmt_stack[-1].append(value_319)
                            value_320 = local_t2p_l3016_aaf11c3d60_314
                            value_321 = _Cell(value_320)
                            _stmt_stack[-1].append(value_321)
                            value_322 = _Cell(True)
                            _stmt_stack[-1].append(value_322)
                            value_323 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_317, value_319, value_321, value_322)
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
                        value_324 = local_t2p_l3016_aaf11c3d60_314
                        value_325 = value_324
                    value_326 = _roots.keep(value_325)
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
                        value_327 = local_t2p_l2994_cd3209d387_53
                        value_328 = _Cell(value_327)
                        _stmt_stack[-1].append(value_328)
                        value_329 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_328)
                        _stmt_stack[-1].append(value_329)
                        local_t2p_l3017_f952c3169c_329 = value_329
                        _roots.scopes[-1].append(local_t2p_l3017_f952c3169c_329)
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
                        value_331 = "StaleAuthorizationError"
                        value_332 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_331,))
                        local_t2p_l3018_a7e44a007d_332 = value_332
                        _roots.scopes[-1].append(local_t2p_l3018_a7e44a007d_332)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_334 = local_t2p_l2995_862335a8ef_62
                            value_335 = _Cell(value_334)
                            _stmt_stack[-1].append(value_335)
                            value_336 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_335)
                            _stmt_stack[-1].append(value_336)
                            local_t2p_l3019_6d383f1730_336 = value_336
                            _roots.scopes[-1].append(local_t2p_l3019_6d383f1730_336)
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
                            value_338 = local_t2p_l3017_f952c3169c_329
                            value_339 = _Cell(value_338)
                            _stmt_stack[-1].append(value_339)
                            value_340 = local_t2p_l3018_a7e44a007d_332
                            value_341 = _Cell(value_340)
                            _stmt_stack[-1].append(value_341)
                            value_342 = local_t2p_l3019_6d383f1730_336
                            value_343 = _Cell(value_342)
                            _stmt_stack[-1].append(value_343)
                            value_344 = _Cell(True)
                            _stmt_stack[-1].append(value_344)
                            value_345 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_339, value_341, value_343, value_344)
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
                        value_346 = local_t2p_l3019_6d383f1730_336
                        value_347 = value_346
                    value_348 = _roots.keep(value_347)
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
                        value_349 = local_t2p_l2994_cd3209d387_53
                        value_350 = _Cell(value_349)
                        _stmt_stack[-1].append(value_350)
                        value_351 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_350)
                        _stmt_stack[-1].append(value_351)
                        local_t2p_l3020_c46e945e50_351 = value_351
                        _roots.scopes[-1].append(local_t2p_l3020_c46e945e50_351)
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
                        value_353 = "apply"
                        value_354 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_353,))
                        local_t2p_l3021_769c770f1d_354 = value_354
                        _roots.scopes[-1].append(local_t2p_l3021_769c770f1d_354)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_356 = local_t2p_l2992_3109e5909f_35
                            value_357 = _Cell(value_356)
                            _stmt_stack[-1].append(value_357)
                            value_358 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_357)
                            _stmt_stack[-1].append(value_358)
                            local_t2p_l3022_f46c52d41d_358 = value_358
                            _roots.scopes[-1].append(local_t2p_l3022_f46c52d41d_358)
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
                            value_360 = local_t2p_l3020_c46e945e50_351
                            value_361 = _Cell(value_360)
                            _stmt_stack[-1].append(value_361)
                            value_362 = local_t2p_l3021_769c770f1d_354
                            value_363 = _Cell(value_362)
                            _stmt_stack[-1].append(value_363)
                            value_364 = local_t2p_l3022_f46c52d41d_358
                            value_365 = _Cell(value_364)
                            _stmt_stack[-1].append(value_365)
                            value_366 = _Cell(True)
                            _stmt_stack[-1].append(value_366)
                            value_367 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_361, value_363, value_365, value_366)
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
                        value_368 = local_t2p_l3022_f46c52d41d_358
                        value_369 = value_368
                    value_370 = _roots.keep(value_369)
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
                        value_371 = local_t2p_l2994_cd3209d387_53
                        value_372 = _Cell(value_371)
                        _stmt_stack[-1].append(value_372)
                        value_373 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_372)
                        _stmt_stack[-1].append(value_373)
                        local_t2p_l3023_338e3cc57d_373 = value_373
                        _roots.scopes[-1].append(local_t2p_l3023_338e3cc57d_373)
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
                        value_375 = "resolveSlotLabel"
                        value_376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_375,))
                        local_t2p_l3024_1beeabeac6_376 = value_376
                        _roots.scopes[-1].append(local_t2p_l3024_1beeabeac6_376)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_378 = local_t2p_l2990_f665050296_17
                            value_379 = _Cell(value_378)
                            _stmt_stack[-1].append(value_379)
                            value_380 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_379)
                            _stmt_stack[-1].append(value_380)
                            local_t2p_l3025_5a66676681_380 = value_380
                            _roots.scopes[-1].append(local_t2p_l3025_5a66676681_380)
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
                            value_382 = local_t2p_l3023_338e3cc57d_373
                            value_383 = _Cell(value_382)
                            _stmt_stack[-1].append(value_383)
                            value_384 = local_t2p_l3024_1beeabeac6_376
                            value_385 = _Cell(value_384)
                            _stmt_stack[-1].append(value_385)
                            value_386 = local_t2p_l3025_5a66676681_380
                            value_387 = _Cell(value_386)
                            _stmt_stack[-1].append(value_387)
                            value_388 = _Cell(True)
                            _stmt_stack[-1].append(value_388)
                            value_389 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_383, value_385, value_387, value_388)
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
                        value_390 = local_t2p_l3025_5a66676681_380
                        value_391 = value_390
                    value_392 = _roots.keep(value_391)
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
                        value_393 = local_t2p_l2994_cd3209d387_53
                        value_394 = _Cell(value_393)
                        _stmt_stack[-1].append(value_394)
                        value_395 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_394)
                        _stmt_stack[-1].append(value_395)
                        local_t2p_l3026_e39d08cf0f_395 = value_395
                        _roots.scopes[-1].append(local_t2p_l3026_e39d08cf0f_395)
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
                        value_397 = "standardHookPropName"
                        value_398 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_397,))
                        local_t2p_l3027_adbab67ac9_398 = value_398
                        _roots.scopes[-1].append(local_t2p_l3027_adbab67ac9_398)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_400 = local_t2p_l2989_ac45644fe9_8
                            value_401 = _Cell(value_400)
                            _stmt_stack[-1].append(value_401)
                            value_402 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_401)
                            _stmt_stack[-1].append(value_402)
                            local_t2p_l3028_59a09373aa_402 = value_402
                            _roots.scopes[-1].append(local_t2p_l3028_59a09373aa_402)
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
                            value_404 = local_t2p_l3026_e39d08cf0f_395
                            value_405 = _Cell(value_404)
                            _stmt_stack[-1].append(value_405)
                            value_406 = local_t2p_l3027_adbab67ac9_398
                            value_407 = _Cell(value_406)
                            _stmt_stack[-1].append(value_407)
                            value_408 = local_t2p_l3028_59a09373aa_402
                            value_409 = _Cell(value_408)
                            _stmt_stack[-1].append(value_409)
                            value_410 = _Cell(True)
                            _stmt_stack[-1].append(value_410)
                            value_411 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_405, value_407, value_409, value_410)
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
                        value_412 = local_t2p_l3028_59a09373aa_402
                        value_413 = value_412
                    value_414 = _roots.keep(value_413)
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
                value_415 = local_t2p_l2993_e5cea47005_44
                value_416 = _Cell(value_415)
                _stmt_stack[-1].append(value_416)
                value_417 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_416)
                _stmt_stack[-1].append(value_417)
                value_418 = _Cell(value_417)
                _stmt_stack[-1].append(value_418)
                value_419 = _Cell("exports")
                _stmt_stack[-1].append(value_419)
                value_420 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_418, value_419)
                _stmt_stack[-1].append(value_420)
                _roots.operands[0].append(value_420)
                return value_420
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
                value_421 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_421)
                return value_421
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_25940____8f2f1b68db = False
def fn_resource_0_mjs_t2p_fn_25940____8f2f1b68db(state, local_t2p_l3109_29bdcc360c_0, local_t2p_l3110_03467bd73a_1, local_t2p_l3111_24f8cf993e_2, local_t2p_l3112_0f9e52150b_3, local_t2p_l3113_ef9a7a62f9_4, local_t2p_l3114_2b5dd8e47c_5, local_t2p_l3115_b7f9135b16_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_25940____8f2f1b68db"
    global _linked_fn_resource_0_mjs_t2p_fn_25940____8f2f1b68db, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_25940____8f2f1b68db:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_25940____8f2f1b68db = True
    with state._heap.frame(state, (local_t2p_l3109_29bdcc360c_0, local_t2p_l3110_03467bd73a_1, local_t2p_l3111_24f8cf993e_2, local_t2p_l3112_0f9e52150b_3, local_t2p_l3113_ef9a7a62f9_4, local_t2p_l3114_2b5dd8e47c_5, local_t2p_l3115_b7f9135b16_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("binding")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l3116_c5b73a65bf_10 = value_10
                _roots.scopes[-1].append(local_t2p_l3116_c5b73a65bf_10)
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
                value_12 = local_t2p_l3116_c5b73a65bf_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = 0.0
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_14,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = local_t2p_l3109_29bdcc360c_0.get()
                    _stmt_stack[-1].append(value_16)
                    value_17 = _Cell(value_16)
                    _stmt_stack[-1].append(value_17)
                    value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell("useContext")
                    _stmt_stack[-1].append(value_20)
                    value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_19, value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = value_21
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l3111_24f8cf993e_2.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _roots.keep(_Vector([value_29], 1))
                        local_t2p_l3117_5fc5e3bfd6_30 = _roots.bind(_Cell(value_30))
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
                    value_32 = _roots.keep(local_t2p_l3117_5fc5e3bfd6_30)
                    value_33 = value_32
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("")
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(False)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_23, value_25, value_34, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_38)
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
                value_40 = local_t2p_l3116_c5b73a65bf_10
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_43, value_45)
                value_47 = value_46
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_47,))
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_49)
                if value_50:
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l3110_03467bd73a_1.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        with _roots.heap.scope_context:
                            try:
                                value_55 = "slot rendered outside the root standard-source provider"
                                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_55,))
                                value_57 = _Cell(value_56)
                                value_58 = _Vector([value_57], 1)
                                local_t2p_l3118_3b84a237d3_58 = _roots.bind(_Cell(value_58))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_60 = _roots.keep(local_t2p_l3118_3b84a237d3_58)
                            value_61 = value_60
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_54, value_62)
                        _stmt_stack[-1].append(value_63)
                        raise _Thrown("_exception_1aae260824799b", value_63, True)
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
                value_64 = local_t2p_l3116_c5b73a65bf_10
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65)
                _stmt_stack[-1].append(value_66)
                raise _Return(value_66)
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
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_67)
                raise _Return(value_67)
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

_linked_fn_resource_0_mjs_t2p_call_28213____48f4f32db3 = False
def fn_resource_0_mjs_t2p_call_28213____48f4f32db3(state, local_t2p_l3318_b6e4c7e105_0, local_t2p_l3319_f8c299f28e_1, local_t2p_l3320_0f29162ea1_2, local_t2p_l3321_1313c503ec_3):
    "Generated function: fn_resource_0_mjs_t2p_call_28213____48f4f32db3"
    global _linked_fn_resource_0_mjs_t2p_call_28213____48f4f32db3, unit_36522bb3f655, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_28213____48f4f32db3:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_28213____48f4f32db3 = True
    with state._heap.frame(state, (local_t2p_l3318_b6e4c7e105_0, local_t2p_l3319_f8c299f28e_1, local_t2p_l3320_0f29162ea1_2, local_t2p_l3321_1313c503ec_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3321_1313c503ec_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3318_b6e4c7e105_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3319_f8c299f28e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3321_1313c503ec_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_36522bb3f655.fn_resource_0_mjs_t2p_fn_28213____302b825360(state, value_6, value_8, value_10, value_15)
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

_linked_fn_resource_0_mjs_t2p_call_29195____349490cb56 = False
def fn_resource_0_mjs_t2p_call_29195____349490cb56(state, local_t2p_l3468_40c44088df_0, local_t2p_l3469_9b2211ab75_1, local_t2p_l3470_fcc3c1e2c8_2, local_t2p_l3471_cc85743ba9_3, local_t2p_l3472_a9e5dc2c64_4, local_t2p_l3473_7292f3eb38_5, local_t2p_l3474_a584154a04_6, local_t2p_l3475_2c9769854e_7, local_t2p_l3476_289290005a_8):
    "Generated function: fn_resource_0_mjs_t2p_call_29195____349490cb56"
    global _linked_fn_resource_0_mjs_t2p_call_29195____349490cb56, unit_6f581fc356f0, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_29195____349490cb56:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_29195____349490cb56 = True
    with state._heap.frame(state, (local_t2p_l3468_40c44088df_0, local_t2p_l3469_9b2211ab75_1, local_t2p_l3470_fcc3c1e2c8_2, local_t2p_l3471_cc85743ba9_3, local_t2p_l3472_a9e5dc2c64_4, local_t2p_l3473_7292f3eb38_5, local_t2p_l3474_a584154a04_6, local_t2p_l3475_2c9769854e_7, local_t2p_l3476_289290005a_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3468_40c44088df_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3469_9b2211ab75_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3470_fcc3c1e2c8_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3471_cc85743ba9_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3472_a9e5dc2c64_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l3476_289290005a_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3473_7292f3eb38_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l3474_a584154a04_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l3476_289290005a_8.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(0.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l3476_289290005a_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(1.0)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l3476_289290005a_8.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(2.0)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_6f581fc356f0.fn_resource_0_mjs_t2p_fn_29195____a067709782(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_30, value_35, value_40)
                _stmt_stack[-1].append(value_41)
                _roots.operands[0].append(value_41)
                return value_41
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

_linked_fn_resource_0_mjs_t2p_fn_36118____c33863968c = False
def fn_resource_0_mjs_t2p_fn_36118____c33863968c(state, local_t2p_l4086_c47bb3c511_0, local_t2p_l4087_a7fe9473eb_1, local_t2p_l4088_a4545e8072_2, local_t2p_l4089_ebfc9f3eb3_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_36118____c33863968c"
    global _linked_fn_resource_0_mjs_t2p_fn_36118____c33863968c, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_36118____c33863968c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_36118____c33863968c = True
    with state._heap.frame(state, (local_t2p_l4086_c47bb3c511_0, local_t2p_l4087_a7fe9473eb_1, local_t2p_l4088_a4545e8072_2, local_t2p_l4089_ebfc9f3eb3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l4086_c47bb3c511_0.get()
                        local_t2p_l4090_9e939c7170_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l4090_9e939c7170_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l4090_9e939c7170_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = "getSnapshot"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l4091_d1dda45a9c_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l4091_d1dda45a9c_12)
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
                        value_14 = local_t2p_l4090_9e939c7170_5
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l4091_d1dda45a9c_12
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_15, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l4092_187b056738_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l4092_187b056738_18)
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
                    value_20 = local_t2p_l4092_187b056738_18
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l4090_9e939c7170_5
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l4091_d1dda45a9c_12
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    with _roots.heap.scope_context:
                        try:
                            value_26 = _Vector([], 0)
                            local_t2p_l4093_716d0c82fd_26 = _roots.bind(_Cell(value_26))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_28 = _roots.keep(local_t2p_l4093_716d0c82fd_26)
                        value_29 = value_28
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_21, value_23, value_25, value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = value_31
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("revision")
                _stmt_stack[-1].append(value_34)
                value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                _roots.operands[0].append(value_35)
                return value_35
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

_linked_fn_resource_0_mjs_t2p_call_44820____e55d3e05f9 = False
def fn_resource_0_mjs_t2p_call_44820____e55d3e05f9(state, local_t2p_l4821_157d6fdc7d_0, local_t2p_l4822_ccf346cd21_1, local_t2p_l4823_be8a57f334_2, local_t2p_l4824_2a8a8acbe8_3, local_t2p_l4825_d7a7043a36_4, local_t2p_l4826_d87801554b_5, local_t2p_l4827_bf2b5fda43_6, local_t2p_l4828_6650087d2e_7, local_t2p_l4829_b9b2a8a981_8):
    "Generated function: fn_resource_0_mjs_t2p_call_44820____e55d3e05f9"
    global _linked_fn_resource_0_mjs_t2p_call_44820____e55d3e05f9, unit_36522bb3f655, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_44820____e55d3e05f9:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_44820____e55d3e05f9 = True
    with state._heap.frame(state, (local_t2p_l4821_157d6fdc7d_0, local_t2p_l4822_ccf346cd21_1, local_t2p_l4823_be8a57f334_2, local_t2p_l4824_2a8a8acbe8_3, local_t2p_l4825_d7a7043a36_4, local_t2p_l4826_d87801554b_5, local_t2p_l4827_bf2b5fda43_6, local_t2p_l4828_6650087d2e_7, local_t2p_l4829_b9b2a8a981_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l4821_157d6fdc7d_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4822_ccf346cd21_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4823_be8a57f334_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4824_2a8a8acbe8_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l4825_d7a7043a36_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l4829_b9b2a8a981_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l4826_d87801554b_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l4827_bf2b5fda43_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l4828_6650087d2e_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l4829_b9b2a8a981_8.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(0.0)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_36522bb3f655.fn_resource_0_mjs_t2p_fn_44820____ba573a26a3(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_32)
                _stmt_stack[-1].append(value_33)
                _roots.operands[0].append(value_33)
                return value_33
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

_linked_fn_resource_0_mjs_t2p_fn_48388____a96a310da4 = False
def fn_resource_0_mjs_t2p_fn_48388____a96a310da4(state, local_t2p_l5051_f4c33507dc_0, local_t2p_l5052_d84e772844_1, local_t2p_l5053_ea8ae35086_2, local_t2p_l5054_0f1669753c_3, local_t2p_l5055_b3e592f4ce_4, local_t2p_l5056_302f570620_5, local_t2p_l5057_a5b6d10dc4_6, local_t2p_l5058_ebdb7a4bc4_7):
    "Generated function: fn_resource_0_mjs_t2p_fn_48388____a96a310da4"
    global _linked_fn_resource_0_mjs_t2p_fn_48388____a96a310da4, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_48388____a96a310da4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_48388____a96a310da4 = True
    with state._heap.frame(state, (local_t2p_l5051_f4c33507dc_0, local_t2p_l5052_d84e772844_1, local_t2p_l5053_ea8ae35086_2, local_t2p_l5054_0f1669753c_3, local_t2p_l5055_b3e592f4ce_4, local_t2p_l5056_302f570620_5, local_t2p_l5057_a5b6d10dc4_6, local_t2p_l5058_ebdb7a4bc4_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_9 = _Cell("Object")
                                _stmt_stack[-1].append(value_9)
                                value_10 = _Cell(True)
                                _stmt_stack[-1].append(value_10)
                                value_11 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_9, value_10)
                                _stmt_stack[-1].append(value_11)
                                local_t2p_l5059_3ecfa92a99_11 = value_11
                                _roots.scopes[-1].append(local_t2p_l5059_3ecfa92a99_11)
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
                                value_13 = local_t2p_l5059_3ecfa92a99_11
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = "keys"
                                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_15,))
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_14, value_17)
                                _stmt_stack[-1].append(value_18)
                                local_t2p_l5060_5defea8beb_18 = value_18
                                _roots.scopes[-1].append(local_t2p_l5060_5defea8beb_18)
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
                                value_20 = local_t2p_l5059_3ecfa92a99_11
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = local_t2p_l5060_5defea8beb_18
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_21, value_23)
                                _stmt_stack[-1].append(value_24)
                                local_t2p_l5061_2873bc95e7_24 = value_24
                                _roots.scopes[-1].append(local_t2p_l5061_2873bc95e7_24)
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
                            value_26 = local_t2p_l5061_2873bc95e7_24
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l5059_3ecfa92a99_11
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l5060_5defea8beb_18
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            with _roots.heap.scope_context:
                                try:
                                    value_32 = local_t2p_l5058_ebdb7a4bc4_7.get()
                                    value_33 = _Cell(value_32)
                                    value_34 = _Vector([value_33], 1)
                                    local_t2p_l5062_4b22123e14_34 = _roots.bind(_Cell(value_34))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_36 = _roots.keep(local_t2p_l5062_4b22123e14_34)
                                value_37 = value_36
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_27, value_29, value_31, value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = value_39
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_41)
                        _stmt_stack[-1].append(value_42)
                        local_t2p_l5063_32fa383298_42 = _roots.bind(_Cell(value_42))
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
                        value_44 = local_t2p_l5063_32fa383298_42.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(0.0)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_45, value_46)
                        local_t2p_l5064_f760c6919f_47 = value_47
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
                        value_49 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_51 = local_t2p_l5064_f760c6919f_47
                                            value_52 = value_51 >= 0.0
                                            value_53 = value_52
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_53:
                                            break
                                        try:
                                            def value_54():
                                                nonlocal local_t2p_l5064_f760c6919f_47
                                                _stmt_stack.append([])
                                                try:
                                                    value_55 = local_t2p_l5063_32fa383298_42.get()
                                                    _stmt_stack[-1].append(value_55)
                                                    value_56 = _Cell(value_55)
                                                    _stmt_stack[-1].append(value_56)
                                                    value_57 = local_t2p_l5064_f760c6919f_47
                                                    value_58 = _Cell(value_57)
                                                    _stmt_stack[-1].append(value_58)
                                                    value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_56, value_58)
                                                    _stmt_stack[-1].append(value_59)
                                                    value_60 = _Cell(value_59)
                                                    _stmt_stack[-1].append(value_60)
                                                    value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_60)
                                                    local_t2p_l5065_81ea81d4a1_61 = value_61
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
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_63 = _Cell("Object")
                                                            _stmt_stack[-1].append(value_63)
                                                            value_64 = _Cell(True)
                                                            _stmt_stack[-1].append(value_64)
                                                            value_65 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_63, value_64)
                                                            _stmt_stack[-1].append(value_65)
                                                            local_t2p_l5066_ff7962162c_65 = value_65
                                                            _roots.scopes[-1].append(local_t2p_l5066_ff7962162c_65)
                                                        with _roots.heap.statement_context:
                                                            value_67 = local_t2p_l5066_ff7962162c_65
                                                            value_68 = _Cell(value_67)
                                                            _stmt_stack[-1].append(value_68)
                                                            value_69 = "hasOwn"
                                                            value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_69,))
                                                            _stmt_stack[-1].append(value_70)
                                                            value_71 = _Cell(value_70)
                                                            _stmt_stack[-1].append(value_71)
                                                            value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_68, value_71)
                                                            _stmt_stack[-1].append(value_72)
                                                            local_t2p_l5067_35980c168a_72 = value_72
                                                            _roots.scopes[-1].append(local_t2p_l5067_35980c168a_72)
                                                        with _roots.heap.statement_context:
                                                            value_74 = local_t2p_l5066_ff7962162c_65
                                                            value_75 = _Cell(value_74)
                                                            _stmt_stack[-1].append(value_75)
                                                            value_76 = local_t2p_l5067_35980c168a_72
                                                            value_77 = _Cell(value_76)
                                                            _stmt_stack[-1].append(value_77)
                                                            value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_75, value_77)
                                                            _stmt_stack[-1].append(value_78)
                                                            local_t2p_l5068_2174e06686_78 = value_78
                                                            _roots.scopes[-1].append(local_t2p_l5068_2174e06686_78)
                                                        value_80 = local_t2p_l5068_2174e06686_78
                                                        value_81 = _Cell(value_80)
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = local_t2p_l5066_ff7962162c_65
                                                        value_83 = _Cell(value_82)
                                                        _stmt_stack[-1].append(value_83)
                                                        value_84 = local_t2p_l5067_35980c168a_72
                                                        value_85 = _Cell(value_84)
                                                        _stmt_stack[-1].append(value_85)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_86 = local_t2p_l5057_a5b6d10dc4_6.get()
                                                                value_87 = _Cell(value_86)
                                                                value_88 = local_t2p_l5065_81ea81d4a1_61
                                                                value_89 = value_88
                                                                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_89,))
                                                                value_91 = _Cell(value_90)
                                                                value_92 = _Vector([value_87, value_91], 2)
                                                                local_t2p_l5069_66ef3e84cd_92 = _roots.bind(_Cell(value_92))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_94 = _roots.keep(local_t2p_l5069_66ef3e84cd_92)
                                                            value_95 = value_94
                                                        value_96 = _Cell(value_95)
                                                        _stmt_stack[-1].append(value_96)
                                                        value_97 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_81, value_83, value_85, value_96)
                                                        _stmt_stack[-1].append(value_97)
                                                        value_98 = value_97
                                                    value_99 = _Cell(value_98)
                                                    _stmt_stack[-1].append(value_99)
                                                    value_100 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_99)
                                                    if value_100:
                                                        with _roots.heap.statement_context:
                                                            value_101 = local_t2p_l5051_f4c33507dc_0.get()
                                                            _stmt_stack[-1].append(value_101)
                                                            value_102 = _Cell(value_101)
                                                            _stmt_stack[-1].append(value_102)
                                                            value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_102)
                                                            _stmt_stack[-1].append(value_103)
                                                            value_104 = _Cell(value_103)
                                                            _stmt_stack[-1].append(value_104)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_105 = local_t2p_l5056_302f570620_5.get()
                                                                    _stmt_stack[-1].append(value_105)
                                                                    value_106 = _Cell(value_105)
                                                                    _stmt_stack[-1].append(value_106)
                                                                    value_107 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_106)
                                                                    value_108 = "" + value_107
                                                                    value_109 = local_t2p_l5065_81ea81d4a1_61
                                                                    value_110 = value_109 + "'"
                                                                    value_111 = " received duplicate prop '" + value_110
                                                                    value_112 = value_108 + value_111
                                                                    value_113 = value_112
                                                                    value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_113,))
                                                                    _stmt_stack[-1].append(value_114)
                                                                    value_115 = _Cell(value_114)
                                                                    _stmt_stack[-1].append(value_115)
                                                                    value_116 = _roots.keep(_Vector([value_115], 1))
                                                                    local_t2p_l5070_ac96653b16_116 = _roots.bind(_Cell(value_116))
                                                                value_118 = _roots.keep(local_t2p_l5070_ac96653b16_116)
                                                                value_119 = value_118
                                                            value_120 = _Cell(value_119)
                                                            _stmt_stack[-1].append(value_120)
                                                            value_121 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_104, value_120)
                                                            _stmt_stack[-1].append(value_121)
                                                            raise _Thrown("_exception_1aae260824799b", value_121, True)
                                                    else:
                                                        pass
                                            value_54()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_122():
                                                nonlocal local_t2p_l5064_f760c6919f_47
                                                _stmt_stack.append([])
                                                try:
                                                    value_123 = local_t2p_l5063_32fa383298_42.get()
                                                    _stmt_stack[-1].append(value_123)
                                                    value_124 = _Cell(value_123)
                                                    _stmt_stack[-1].append(value_124)
                                                    value_125 = local_t2p_l5064_f760c6919f_47
                                                    value_126 = value_125 + 1.0
                                                    value_127 = _Cell(value_126)
                                                    _stmt_stack[-1].append(value_127)
                                                    value_128 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_124, value_127)
                                                    local_t2p_l5064_f760c6919f_47 = value_128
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
                                            value_122()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_50:
                                if value_50.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l5071_562c20205d_128 = _roots.bind(_Cell(value_50.value))
                                        with _roots.heap.statement_context:
                                            value_130 = None
                                            try:
                                                try:
                                                    def value_132():
                                                        nonlocal local_t2p_l5064_f760c6919f_47
                                                        with _roots.heap.statement_context:
                                                            value_133 = local_t2p_l5063_32fa383298_42.get()
                                                            _stmt_stack[-1].append(value_133)
                                                            value_134 = _Cell(value_133)
                                                            _stmt_stack[-1].append(value_134)
                                                            value_135 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_134)
                                                    value_132()
                                                except _Thrown as value_131:
                                                    if value_131.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l5072_ed0e9de60e_135 = _roots.bind(_Cell(value_131.value))
                                                    else:
                                                        raise
                                            except BaseException as value_131:
                                                value_130 = value_131
                                            if not isinstance(value_130, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_130):
                                                        pass
                                                except BaseException as value_131:
                                                    value_130 = value_131
                                            if value_130 is not None:
                                                raise value_130
                                        _stmt_stack.append([])
                                        try:
                                            value_137 = local_t2p_l5071_562c20205d_128.get()
                                            _stmt_stack[-1].append(value_137)
                                            raise _Thrown("_exception_1aae260824799b", value_137, True)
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
                        except BaseException as value_50:
                            value_49 = value_50
                        if not isinstance(value_49, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_49):
                                    _stmt_stack.append([])
                                    try:
                                        value_138 = local_t2p_l5063_32fa383298_42.get()
                                        _stmt_stack[-1].append(value_138)
                                        value_139 = _Cell(value_138)
                                        _stmt_stack[-1].append(value_139)
                                        value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_139)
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
                            except BaseException as value_50:
                                value_49 = value_50
                        if value_49 is not None:
                            raise value_49
            _stmt_stack.append([])
            try:
                value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_141)
                raise _Return(value_141)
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

_linked_fn_resource_0_mjs_t2p_fn_53627____6fd377197b = False
def fn_resource_0_mjs_t2p_fn_53627____6fd377197b(state, local_t2p_l5472_f8648dd2d1_0, local_t2p_l5473_b75e24297f_1, local_t2p_l5474_94ed169056_2, local_t2p_l5475_5d0c28dc23_3, local_t2p_l5476_3e8eca2f1f_4, local_t2p_l5477_846a28ad1d_5, local_t2p_l5478_922787d4e6_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_53627____6fd377197b"
    global _linked_fn_resource_0_mjs_t2p_fn_53627____6fd377197b, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_53627____6fd377197b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_53627____6fd377197b = True
    with state._heap.frame(state, (local_t2p_l5472_f8648dd2d1_0, local_t2p_l5473_b75e24297f_1, local_t2p_l5474_94ed169056_2, local_t2p_l5475_5d0c28dc23_3, local_t2p_l5476_3e8eca2f1f_4, local_t2p_l5477_846a28ad1d_5, local_t2p_l5478_922787d4e6_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l5474_94ed169056_2.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l5479_257f2e1607_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l5479_257f2e1607_10)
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
                        value_12 = local_t2p_l5479_257f2e1607_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "reportFactoryError"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l5480_441c333f61_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l5480_441c333f61_17)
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
                        value_19 = local_t2p_l5479_257f2e1607_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l5480_441c333f61_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l5481_ceaba72030_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l5481_ceaba72030_23)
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
                    value_25 = local_t2p_l5481_ceaba72030_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l5479_257f2e1607_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l5480_441c333f61_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l5472_f8648dd2d1_0.get()
                            value_32 = _Cell(value_31)
                            value_33 = local_t2p_l5473_b75e24297f_1.get()
                            value_34 = _Cell(value_33)
                            value_35 = local_t2p_l5478_922787d4e6_6.get()
                            value_36 = _Cell(value_35)
                            value_37 = _Vector([value_32, value_34, value_36], 3)
                            local_t2p_l5482_c12267081a_37 = _roots.bind(_Cell(value_37))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_39 = _roots.keep(local_t2p_l5482_c12267081a_37)
                        value_40 = value_39
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_26, value_28, value_30, value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = value_42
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
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_44)
                return value_44
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_56420____8432cdcd49 = False
def fn_resource_0_mjs_t2p_fn_56420____8432cdcd49(state, local_t2p_l5790_b050f8a443_0, local_t2p_l5791_91e8038690_1, local_t2p_l5792_e57c78ea02_2, local_t2p_l5793_775e1b11de_3, local_t2p_l5794_405f697ccb_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_56420____8432cdcd49"
    global _linked_fn_resource_0_mjs_t2p_fn_56420____8432cdcd49, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_56420____8432cdcd49:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_56420____8432cdcd49 = True
    with state._heap.frame(state, (local_t2p_l5790_b050f8a443_0, local_t2p_l5791_91e8038690_1, local_t2p_l5792_e57c78ea02_2, local_t2p_l5793_775e1b11de_3, local_t2p_l5794_405f697ccb_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l5793_775e1b11de_3.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("options")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("order")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l5795_479a5730b1_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l5795_479a5730b1_12)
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
                    value_14 = local_t2p_l5795_479a5730b1_12
                    value_15 = value_14.tag
                    value_16 = value_15 == 0
                    value_17 = value_16
                    if not value_16:
                        value_18 = local_t2p_l5795_479a5730b1_12
                        value_19 = value_18.tag
                        value_20 = value_19 == 1
                        value_17 = value_20
                    if value_17:
                        value_22 = 0.0
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        value_21 = value_23
                    else:
                        value_24 = local_t2p_l5795_479a5730b1_12
                        value_21 = value_24
                    value_25 = _roots.keep(value_21)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l5794_405f697ccb_4.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("options")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_28, value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell("order")
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_31, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l5796_203a257432_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l5796_203a257432_33)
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
                    value_35 = local_t2p_l5796_203a257432_33
                    value_36 = value_35.tag
                    value_37 = value_36 == 0
                    value_38 = value_37
                    if not value_37:
                        value_39 = local_t2p_l5796_203a257432_33
                        value_40 = value_39.tag
                        value_41 = value_40 == 1
                        value_38 = value_41
                    if value_38:
                        value_43 = 0.0
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_43,))
                        _stmt_stack[-1].append(value_44)
                        value_42 = value_44
                    else:
                        value_45 = local_t2p_l5796_203a257432_33
                        value_42 = value_45
                    value_46 = _roots.keep(value_42)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSubtract_356315____6f70862c4f(state, value_26, value_47)
                _stmt_stack[-1].append(value_48)
                _roots.operands[0].append(value_48)
                return value_48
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

_linked_fn_resource_0_mjs_t2p_fn_56957____47a19fbd4a = False
def fn_resource_0_mjs_t2p_fn_56957____47a19fbd4a(state, local_t2p_l5921_13e3f0a304_0, local_t2p_l5922_2d5997253b_1, local_t2p_l5923_cbca1359a0_2, local_t2p_l5924_c599b6762f_3, local_t2p_l5925_b287a1278d_4, local_t2p_l5926_760e19495c_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_56957____47a19fbd4a"
    global _linked_fn_resource_0_mjs_t2p_fn_56957____47a19fbd4a, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_a75de213592d, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_56957____47a19fbd4a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_56957____47a19fbd4a = True
    with state._heap.frame(state, (local_t2p_l5921_13e3f0a304_0, local_t2p_l5922_2d5997253b_1, local_t2p_l5923_cbca1359a0_2, local_t2p_l5924_c599b6762f_3, local_t2p_l5925_b287a1278d_4, local_t2p_l5926_760e19495c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l5925_b287a1278d_4.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("length")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l5926_760e19495c_5.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("length")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_11, value_16)
                        value_18 = value_17
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l5927_4c57a17ab5_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l5927_4c57a17ab5_19)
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
                    value_21 = local_t2p_l5927_4c57a17ab5_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_22)
                    if value_23:
                        with _roots.heap.scope_context:
                            try:
                                value_25 = local_t2p_l5925_b287a1278d_4.get()
                                local_t2p_l5928_7e6904a013_25 = value_25
                                _roots.scopes[-1].append(local_t2p_l5928_7e6904a013_25)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l5928_7e6904a013_25
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = "every"
                                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_29,))
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_28, value_31)
                                _stmt_stack[-1].append(value_32)
                                local_t2p_l5929_46f9a87d74_32 = value_32
                                _roots.scopes[-1].append(local_t2p_l5929_46f9a87d74_32)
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
                                value_34 = local_t2p_l5928_7e6904a013_25
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l5929_46f9a87d74_32
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_35, value_37)
                                _stmt_stack[-1].append(value_38)
                                local_t2p_l5930_7dd4ae37e9_38 = value_38
                                _roots.scopes[-1].append(local_t2p_l5930_7dd4ae37e9_38)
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
                            value_40 = local_t2p_l5930_7dd4ae37e9_38
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = local_t2p_l5928_7e6904a013_25
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = local_t2p_l5929_46f9a87d74_32
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_46 = _Cell("")
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell("(entry,index)=>entry===b[index]")
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell(False)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(True)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = local_t2p_l5926_760e19495c_5.get()
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    def value_53(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_a75de213592d.fn_resource_0_mjs_t2p_call_57018____a54a0fc5e8(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_54 = capture0.get()
                                            value_55 = _storage._copy_1aae260824799b(value_54, True)
                                            value_56 = _Cell(value_55)
                                            return value_53(value_56)
                                        return _Function(unit_a75de213592d.fn_resource_0_mjs_t2p_call_57018____a54a0fc5e8, invoke, clone, state._function_code(unit_a75de213592d.fn_resource_0_mjs_t2p_call_57018____a54a0fc5e8), (state, capture0,))
                                    value_57 = _roots.keep(value_53(value_52))
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_46, value_47, value_48, value_49, value_50, value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _roots.keep(_Vector([value_60], 1))
                                    local_t2p_l5931_fa1145bd9d_61 = _roots.bind(_Cell(value_61))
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
                                value_63 = _roots.keep(local_t2p_l5931_fa1145bd9d_61)
                                value_64 = value_63
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_41, value_43, value_45, value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = value_66
                        value_24 = value_67
                    else:
                        value_68 = local_t2p_l5927_4c57a17ab5_19
                        value_24 = value_68
                    value_69 = _roots.keep(value_24)
                _roots.operands[0].append(value_69)
                return value_69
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
                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_70)
                return value_70
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_57051____8309c6f1ff = False
def fn_resource_0_mjs_t2p_fn_57051____8309c6f1ff(state, local_t2p_l5936_243fda5e1d_0, local_t2p_l5937_1c150fbd09_1, local_t2p_l5938_94d185ecb3_2, local_t2p_l5939_3f3de6106b_3, local_t2p_l5940_eb0df4abe3_4, local_t2p_l5941_928f7c9a0e_5, local_t2p_l5942_51ae26eb99_6, local_t2p_l5943_391e553f2c_7, local_t2p_l5944_61aad1f76e_8, local_t2p_l5945_e8f89df80c_9, local_t2p_l5946_8680263b58_10, local_t2p_l5947_e9eead24cb_11, local_t2p_l5948_e11606c75f_12):
    "Generated function: fn_resource_0_mjs_t2p_fn_57051____8309c6f1ff"
    global _linked_fn_resource_0_mjs_t2p_fn_57051____8309c6f1ff, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_57051____8309c6f1ff:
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
        _linked_fn_resource_0_mjs_t2p_fn_57051____8309c6f1ff = True
    with state._heap.frame(state, (local_t2p_l5936_243fda5e1d_0, local_t2p_l5937_1c150fbd09_1, local_t2p_l5938_94d185ecb3_2, local_t2p_l5939_3f3de6106b_3, local_t2p_l5940_eb0df4abe3_4, local_t2p_l5941_928f7c9a0e_5, local_t2p_l5942_51ae26eb99_6, local_t2p_l5943_391e553f2c_7, local_t2p_l5944_61aad1f76e_8, local_t2p_l5945_e8f89df80c_9, local_t2p_l5946_8680263b58_10, local_t2p_l5947_e9eead24cb_11, local_t2p_l5948_e11606c75f_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = _Cell("bySpec")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l5949_8ab123a1c5_16 = value_16
                _roots.scopes[-1].append(local_t2p_l5949_8ab123a1c5_16)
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
                value_18 = _Cell("bySlot")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l5950_cedf4a1c17_20 = value_20
                _roots.scopes[-1].append(local_t2p_l5950_cedf4a1c17_20)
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
                value_22 = _Cell("chains")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(True)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l5951_32f6cdfae4_24 = value_24
                _roots.scopes[-1].append(local_t2p_l5951_32f6cdfae4_24)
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
                value_26 = _Cell("version")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(False)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l5952_840c3d9e0c_28 = value_28
                _roots.scopes[-1].append(local_t2p_l5952_840c3d9e0c_28)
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
                value_30 = _Cell("cached")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(False)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                local_t2p_l5953_c1b117d9aa_32 = value_32
                _roots.scopes[-1].append(local_t2p_l5953_c1b117d9aa_32)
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
                value_34 = _Cell("layers")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(False)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l5954_b89a7905b2_36 = value_36
                _roots.scopes[-1].append(local_t2p_l5954_b89a7905b2_36)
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
                value_38 = _Cell("chain")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(False)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                local_t2p_l5955_4ddfcebb91_40 = value_40
                _roots.scopes[-1].append(local_t2p_l5955_4ddfcebb91_40)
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
                value_42 = local_t2p_l5949_8ab123a1c5_16
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_44 = local_t2p_l5939_3f3de6106b_3.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45)
                        _stmt_stack[-1].append(value_46)
                        local_t2p_l5956_10c42a55f1_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l5956_10c42a55f1_46)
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
                        value_48 = local_t2p_l5956_10c42a55f1_46
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = "get"
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_50,))
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_49, value_52)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l5957_f9877b8d1f_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l5957_f9877b8d1f_53)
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
                        value_55 = local_t2p_l5956_10c42a55f1_46
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l5957_f9877b8d1f_53
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_56, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l5958_5271bf52e9_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l5958_5271bf52e9_59)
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
                    value_61 = local_t2p_l5958_5271bf52e9_59
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = local_t2p_l5956_10c42a55f1_46
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l5957_f9877b8d1f_53
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    with _roots.heap.scope_context:
                        try:
                            value_67 = local_t2p_l5945_e8f89df80c_9.get()
                            value_68 = _Cell(value_67)
                            value_69 = _Vector([value_68], 1)
                            local_t2p_l5959_1dca8df7aa_69 = _roots.bind(_Cell(value_69))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_71 = _roots.keep(local_t2p_l5959_1dca8df7aa_69)
                        value_72 = value_71
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_62, value_64, value_66, value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = value_74
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_43, value_76)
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
                value_78 = local_t2p_l5949_8ab123a1c5_16
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                with _roots.heap.scope_context:
                    try:
                        value_82 = 0.0
                        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_82,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_84)
                    value_85 = value_84
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_81, value_86)
                value_88 = value_87
                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_88,))
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_90)
                if value_91:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_92 = _Cell("WeakMap")
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(True)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_92, value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_96 = _Vector([], 0)
                                            local_t2p_l5960_a70fdb23dd_96 = _roots.bind(_Cell(value_96))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_98 = _roots.keep(local_t2p_l5960_a70fdb23dd_96)
                                        value_99 = value_98
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_95, value_100)
                                    _stmt_stack[-1].append(value_101)
                                    local_t2p_l5961_2856949c0f_101 = value_101
                                    _roots.scopes[-1].append(local_t2p_l5961_2856949c0f_101)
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
                                    value_103 = local_t2p_l5949_8ab123a1c5_16
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = local_t2p_l5961_2856949c0f_101
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_104, value_106)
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
                                value_108 = local_t2p_l5961_2856949c0f_101
                                value_109 = value_108
                            value_110 = _roots.keep(value_109)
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
                                value_111 = local_t2p_l5939_3f3de6106b_3.get()
                                _stmt_stack[-1].append(value_111)
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_112)
                                _stmt_stack[-1].append(value_113)
                                local_t2p_l5962_3131b4056c_113 = value_113
                                _roots.scopes[-1].append(local_t2p_l5962_3131b4056c_113)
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
                                value_115 = local_t2p_l5962_3131b4056c_113
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = "set"
                                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_117,))
                                _stmt_stack[-1].append(value_118)
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_116, value_119)
                                _stmt_stack[-1].append(value_120)
                                local_t2p_l5963_b327ef9474_120 = value_120
                                _roots.scopes[-1].append(local_t2p_l5963_b327ef9474_120)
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
                                value_122 = local_t2p_l5962_3131b4056c_113
                                value_123 = _Cell(value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = local_t2p_l5963_b327ef9474_120
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_123, value_125)
                                _stmt_stack[-1].append(value_126)
                                local_t2p_l5964_5252a72e41_126 = value_126
                                _roots.scopes[-1].append(local_t2p_l5964_5252a72e41_126)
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
                            value_128 = local_t2p_l5964_5252a72e41_126
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = local_t2p_l5962_3131b4056c_113
                            value_131 = _Cell(value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = local_t2p_l5963_b327ef9474_120
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_134 = local_t2p_l5945_e8f89df80c_9.get()
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = _Cell(value_134)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = local_t2p_l5949_8ab123a1c5_16
                                    value_137 = _Cell(value_136)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_137)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = _roots.keep(_Vector([value_135, value_139], 2))
                                    local_t2p_l5965_b4a89edd86_140 = _roots.bind(_Cell(value_140))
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
                                value_142 = _roots.keep(local_t2p_l5965_b4a89edd86_140)
                                value_143 = value_142
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_129, value_131, value_133, value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = value_145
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
                value_147 = local_t2p_l5950_cedf4a1c17_20
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_149 = local_t2p_l5949_8ab123a1c5_16
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_150)
                        _stmt_stack[-1].append(value_151)
                        local_t2p_l5966_7f7ca26921_151 = value_151
                        _roots.scopes[-1].append(local_t2p_l5966_7f7ca26921_151)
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
                        value_153 = local_t2p_l5966_7f7ca26921_151
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = "get"
                        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_155,))
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_154, value_157)
                        _stmt_stack[-1].append(value_158)
                        local_t2p_l5967_25ba0be8a3_158 = value_158
                        _roots.scopes[-1].append(local_t2p_l5967_25ba0be8a3_158)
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
                        value_160 = local_t2p_l5966_7f7ca26921_151
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = local_t2p_l5967_25ba0be8a3_158
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_161, value_163)
                        _stmt_stack[-1].append(value_164)
                        local_t2p_l5968_9e22c16559_164 = value_164
                        _roots.scopes[-1].append(local_t2p_l5968_9e22c16559_164)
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
                    value_166 = local_t2p_l5968_9e22c16559_164
                    value_167 = _Cell(value_166)
                    _stmt_stack[-1].append(value_167)
                    value_168 = local_t2p_l5966_7f7ca26921_151
                    value_169 = _Cell(value_168)
                    _stmt_stack[-1].append(value_169)
                    value_170 = local_t2p_l5967_25ba0be8a3_158
                    value_171 = _Cell(value_170)
                    _stmt_stack[-1].append(value_171)
                    with _roots.heap.scope_context:
                        try:
                            value_172 = local_t2p_l5947_e9eead24cb_11.get()
                            value_173 = _Cell(value_172)
                            value_174 = _Vector([value_173], 1)
                            local_t2p_l5969_4795cee7dc_174 = _roots.bind(_Cell(value_174))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_176 = _roots.keep(local_t2p_l5969_4795cee7dc_174)
                        value_177 = value_176
                    value_178 = _Cell(value_177)
                    _stmt_stack[-1].append(value_178)
                    value_179 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_167, value_169, value_171, value_178)
                    _stmt_stack[-1].append(value_179)
                    value_180 = value_179
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_148, value_181)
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
                value_183 = local_t2p_l5950_cedf4a1c17_20
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                with _roots.heap.scope_context:
                    try:
                        value_187 = 0.0
                        value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_187,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_189)
                    value_190 = value_189
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_186, value_191)
                value_193 = value_192
                value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_193,))
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_195)
                if value_196:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_197 = _Cell("Map")
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = _Cell(True)
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_197, value_198)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = _Cell(value_199)
                                    _stmt_stack[-1].append(value_200)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_201 = _Vector([], 0)
                                            local_t2p_l5970_e544bf8cf1_201 = _roots.bind(_Cell(value_201))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_203 = _roots.keep(local_t2p_l5970_e544bf8cf1_201)
                                        value_204 = value_203
                                    value_205 = _Cell(value_204)
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_200, value_205)
                                    _stmt_stack[-1].append(value_206)
                                    local_t2p_l5971_03c2df4a55_206 = value_206
                                    _roots.scopes[-1].append(local_t2p_l5971_03c2df4a55_206)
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
                                    value_208 = local_t2p_l5950_cedf4a1c17_20
                                    value_209 = _Cell(value_208)
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = local_t2p_l5971_03c2df4a55_206
                                    value_211 = _Cell(value_210)
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_209, value_211)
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
                                value_213 = local_t2p_l5971_03c2df4a55_206
                                value_214 = value_213
                            value_215 = _roots.keep(value_214)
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
                                value_216 = local_t2p_l5949_8ab123a1c5_16
                                value_217 = _Cell(value_216)
                                _stmt_stack[-1].append(value_217)
                                value_218 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_217)
                                _stmt_stack[-1].append(value_218)
                                local_t2p_l5972_b3138b084e_218 = value_218
                                _roots.scopes[-1].append(local_t2p_l5972_b3138b084e_218)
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
                                value_220 = local_t2p_l5972_b3138b084e_218
                                value_221 = _Cell(value_220)
                                _stmt_stack[-1].append(value_221)
                                value_222 = "set"
                                value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_222,))
                                _stmt_stack[-1].append(value_223)
                                value_224 = _Cell(value_223)
                                _stmt_stack[-1].append(value_224)
                                value_225 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_221, value_224)
                                _stmt_stack[-1].append(value_225)
                                local_t2p_l5973_7c4a397123_225 = value_225
                                _roots.scopes[-1].append(local_t2p_l5973_7c4a397123_225)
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
                                value_227 = local_t2p_l5972_b3138b084e_218
                                value_228 = _Cell(value_227)
                                _stmt_stack[-1].append(value_228)
                                value_229 = local_t2p_l5973_7c4a397123_225
                                value_230 = _Cell(value_229)
                                _stmt_stack[-1].append(value_230)
                                value_231 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_228, value_230)
                                _stmt_stack[-1].append(value_231)
                                local_t2p_l5974_967a59fc68_231 = value_231
                                _roots.scopes[-1].append(local_t2p_l5974_967a59fc68_231)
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
                            value_233 = local_t2p_l5974_967a59fc68_231
                            value_234 = _Cell(value_233)
                            _stmt_stack[-1].append(value_234)
                            value_235 = local_t2p_l5972_b3138b084e_218
                            value_236 = _Cell(value_235)
                            _stmt_stack[-1].append(value_236)
                            value_237 = local_t2p_l5973_7c4a397123_225
                            value_238 = _Cell(value_237)
                            _stmt_stack[-1].append(value_238)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_239 = local_t2p_l5947_e9eead24cb_11.get()
                                    _stmt_stack[-1].append(value_239)
                                    value_240 = _Cell(value_239)
                                    _stmt_stack[-1].append(value_240)
                                    value_241 = local_t2p_l5950_cedf4a1c17_20
                                    value_242 = _Cell(value_241)
                                    _stmt_stack[-1].append(value_242)
                                    value_243 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_242)
                                    _stmt_stack[-1].append(value_243)
                                    value_244 = _Cell(value_243)
                                    _stmt_stack[-1].append(value_244)
                                    value_245 = _roots.keep(_Vector([value_240, value_244], 2))
                                    local_t2p_l5975_3865175715_245 = _roots.bind(_Cell(value_245))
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
                                value_247 = _roots.keep(local_t2p_l5975_3865175715_245)
                                value_248 = value_247
                            value_249 = _Cell(value_248)
                            _stmt_stack[-1].append(value_249)
                            value_250 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_234, value_236, value_238, value_249)
                            _stmt_stack[-1].append(value_250)
                            value_251 = value_250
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
                value_252 = local_t2p_l5951_32f6cdfae4_24
                value_253 = _Cell(value_252)
                _stmt_stack[-1].append(value_253)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_254 = local_t2p_l5950_cedf4a1c17_20
                        value_255 = _Cell(value_254)
                        _stmt_stack[-1].append(value_255)
                        value_256 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_255)
                        _stmt_stack[-1].append(value_256)
                        local_t2p_l5976_410e1721be_256 = value_256
                        _roots.scopes[-1].append(local_t2p_l5976_410e1721be_256)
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
                        value_258 = local_t2p_l5976_410e1721be_256
                        value_259 = _Cell(value_258)
                        _stmt_stack[-1].append(value_259)
                        value_260 = "get"
                        value_261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_260,))
                        _stmt_stack[-1].append(value_261)
                        value_262 = _Cell(value_261)
                        _stmt_stack[-1].append(value_262)
                        value_263 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_259, value_262)
                        _stmt_stack[-1].append(value_263)
                        local_t2p_l5977_d3ed0bff35_263 = value_263
                        _roots.scopes[-1].append(local_t2p_l5977_d3ed0bff35_263)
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
                        value_265 = local_t2p_l5976_410e1721be_256
                        value_266 = _Cell(value_265)
                        _stmt_stack[-1].append(value_266)
                        value_267 = local_t2p_l5977_d3ed0bff35_263
                        value_268 = _Cell(value_267)
                        _stmt_stack[-1].append(value_268)
                        value_269 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_266, value_268)
                        _stmt_stack[-1].append(value_269)
                        local_t2p_l5978_56a1bc7a6a_269 = value_269
                        _roots.scopes[-1].append(local_t2p_l5978_56a1bc7a6a_269)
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
                    value_271 = local_t2p_l5978_56a1bc7a6a_269
                    value_272 = _Cell(value_271)
                    _stmt_stack[-1].append(value_272)
                    value_273 = local_t2p_l5976_410e1721be_256
                    value_274 = _Cell(value_273)
                    _stmt_stack[-1].append(value_274)
                    value_275 = local_t2p_l5977_d3ed0bff35_263
                    value_276 = _Cell(value_275)
                    _stmt_stack[-1].append(value_276)
                    with _roots.heap.scope_context:
                        try:
                            value_277 = local_t2p_l5946_8680263b58_10.get()
                            value_278 = _Cell(value_277)
                            value_279 = _Vector([value_278], 1)
                            local_t2p_l5979_55e36d5a83_279 = _roots.bind(_Cell(value_279))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_281 = _roots.keep(local_t2p_l5979_55e36d5a83_279)
                        value_282 = value_281
                    value_283 = _Cell(value_282)
                    _stmt_stack[-1].append(value_283)
                    value_284 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_272, value_274, value_276, value_283)
                    _stmt_stack[-1].append(value_284)
                    value_285 = value_284
                value_286 = _Cell(value_285)
                _stmt_stack[-1].append(value_286)
                value_287 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_253, value_286)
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
                value_288 = local_t2p_l5951_32f6cdfae4_24
                value_289 = _Cell(value_288)
                _stmt_stack[-1].append(value_289)
                value_290 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_289)
                _stmt_stack[-1].append(value_290)
                value_291 = _Cell(value_290)
                _stmt_stack[-1].append(value_291)
                with _roots.heap.scope_context:
                    try:
                        value_292 = 0.0
                        value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_292,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_294)
                    value_295 = value_294
                value_296 = _Cell(value_295)
                _stmt_stack[-1].append(value_296)
                value_297 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_291, value_296)
                value_298 = value_297
                value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_298,))
                _stmt_stack[-1].append(value_299)
                value_300 = _Cell(value_299)
                _stmt_stack[-1].append(value_300)
                value_301 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_300)
                if value_301:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_302 = _Cell("Map")
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = _Cell(True)
                                    _stmt_stack[-1].append(value_303)
                                    value_304 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_302, value_303)
                                    _stmt_stack[-1].append(value_304)
                                    value_305 = _Cell(value_304)
                                    _stmt_stack[-1].append(value_305)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_306 = _Vector([], 0)
                                            local_t2p_l5980_bb1e8b1e2e_306 = _roots.bind(_Cell(value_306))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_308 = _roots.keep(local_t2p_l5980_bb1e8b1e2e_306)
                                        value_309 = value_308
                                    value_310 = _Cell(value_309)
                                    _stmt_stack[-1].append(value_310)
                                    value_311 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_305, value_310)
                                    _stmt_stack[-1].append(value_311)
                                    local_t2p_l5981_8efec676e1_311 = value_311
                                    _roots.scopes[-1].append(local_t2p_l5981_8efec676e1_311)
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
                                    value_313 = local_t2p_l5951_32f6cdfae4_24
                                    value_314 = _Cell(value_313)
                                    _stmt_stack[-1].append(value_314)
                                    value_315 = local_t2p_l5981_8efec676e1_311
                                    value_316 = _Cell(value_315)
                                    _stmt_stack[-1].append(value_316)
                                    value_317 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_314, value_316)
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
                                value_318 = local_t2p_l5981_8efec676e1_311
                                value_319 = value_318
                            value_320 = _roots.keep(value_319)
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
                                value_321 = local_t2p_l5950_cedf4a1c17_20
                                value_322 = _Cell(value_321)
                                _stmt_stack[-1].append(value_322)
                                value_323 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_322)
                                _stmt_stack[-1].append(value_323)
                                local_t2p_l5982_678ddbcc4e_323 = value_323
                                _roots.scopes[-1].append(local_t2p_l5982_678ddbcc4e_323)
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
                                value_325 = local_t2p_l5982_678ddbcc4e_323
                                value_326 = _Cell(value_325)
                                _stmt_stack[-1].append(value_326)
                                value_327 = "set"
                                value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_327,))
                                _stmt_stack[-1].append(value_328)
                                value_329 = _Cell(value_328)
                                _stmt_stack[-1].append(value_329)
                                value_330 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_326, value_329)
                                _stmt_stack[-1].append(value_330)
                                local_t2p_l5983_6fbd2141ac_330 = value_330
                                _roots.scopes[-1].append(local_t2p_l5983_6fbd2141ac_330)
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
                                value_332 = local_t2p_l5982_678ddbcc4e_323
                                value_333 = _Cell(value_332)
                                _stmt_stack[-1].append(value_333)
                                value_334 = local_t2p_l5983_6fbd2141ac_330
                                value_335 = _Cell(value_334)
                                _stmt_stack[-1].append(value_335)
                                value_336 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_333, value_335)
                                _stmt_stack[-1].append(value_336)
                                local_t2p_l5984_6572706a56_336 = value_336
                                _roots.scopes[-1].append(local_t2p_l5984_6572706a56_336)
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
                            value_338 = local_t2p_l5984_6572706a56_336
                            value_339 = _Cell(value_338)
                            _stmt_stack[-1].append(value_339)
                            value_340 = local_t2p_l5982_678ddbcc4e_323
                            value_341 = _Cell(value_340)
                            _stmt_stack[-1].append(value_341)
                            value_342 = local_t2p_l5983_6fbd2141ac_330
                            value_343 = _Cell(value_342)
                            _stmt_stack[-1].append(value_343)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_344 = local_t2p_l5946_8680263b58_10.get()
                                    _stmt_stack[-1].append(value_344)
                                    value_345 = _Cell(value_344)
                                    _stmt_stack[-1].append(value_345)
                                    value_346 = local_t2p_l5951_32f6cdfae4_24
                                    value_347 = _Cell(value_346)
                                    _stmt_stack[-1].append(value_347)
                                    value_348 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_347)
                                    _stmt_stack[-1].append(value_348)
                                    value_349 = _Cell(value_348)
                                    _stmt_stack[-1].append(value_349)
                                    value_350 = _roots.keep(_Vector([value_345, value_349], 2))
                                    local_t2p_l5985_e6df553854_350 = _roots.bind(_Cell(value_350))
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
                                value_352 = _roots.keep(local_t2p_l5985_e6df553854_350)
                                value_353 = value_352
                            value_354 = _Cell(value_353)
                            _stmt_stack[-1].append(value_354)
                            value_355 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_339, value_341, value_343, value_354)
                            _stmt_stack[-1].append(value_355)
                            value_356 = value_355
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
                value_357 = local_t2p_l5952_840c3d9e0c_28
                value_358 = _Cell(value_357)
                _stmt_stack[-1].append(value_358)
                with _roots.heap.scope_context:
                    try:
                        value_359 = local_t2p_l5945_e8f89df80c_9.get()
                        local_t2p_l5986_d85da8b072_359 = value_359
                        _roots.scopes[-1].append(local_t2p_l5986_d85da8b072_359)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_361 = local_t2p_l5986_d85da8b072_359
                        value_362 = _Cell(value_361)
                        _stmt_stack[-1].append(value_362)
                        value_363 = "getVersion"
                        value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_363,))
                        _stmt_stack[-1].append(value_364)
                        value_365 = _Cell(value_364)
                        _stmt_stack[-1].append(value_365)
                        value_366 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_362, value_365)
                        _stmt_stack[-1].append(value_366)
                        local_t2p_l5987_34322b72c6_366 = value_366
                        _roots.scopes[-1].append(local_t2p_l5987_34322b72c6_366)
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
                        value_368 = local_t2p_l5986_d85da8b072_359
                        value_369 = _Cell(value_368)
                        _stmt_stack[-1].append(value_369)
                        value_370 = local_t2p_l5987_34322b72c6_366
                        value_371 = _Cell(value_370)
                        _stmt_stack[-1].append(value_371)
                        value_372 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_369, value_371)
                        _stmt_stack[-1].append(value_372)
                        local_t2p_l5988_da93ab3b43_372 = value_372
                        _roots.scopes[-1].append(local_t2p_l5988_da93ab3b43_372)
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
                    value_374 = local_t2p_l5988_da93ab3b43_372
                    value_375 = _Cell(value_374)
                    _stmt_stack[-1].append(value_375)
                    value_376 = local_t2p_l5986_d85da8b072_359
                    value_377 = _Cell(value_376)
                    _stmt_stack[-1].append(value_377)
                    value_378 = local_t2p_l5987_34322b72c6_366
                    value_379 = _Cell(value_378)
                    _stmt_stack[-1].append(value_379)
                    with _roots.heap.scope_context:
                        try:
                            value_380 = local_t2p_l5946_8680263b58_10.get()
                            value_381 = _Cell(value_380)
                            value_382 = _Vector([value_381], 1)
                            local_t2p_l5989_9b14e0ae60_382 = _roots.bind(_Cell(value_382))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_384 = _roots.keep(local_t2p_l5989_9b14e0ae60_382)
                        value_385 = value_384
                    value_386 = _Cell(value_385)
                    _stmt_stack[-1].append(value_386)
                    value_387 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_375, value_377, value_379, value_386)
                    _stmt_stack[-1].append(value_387)
                    value_388 = value_387
                value_389 = _Cell(value_388)
                _stmt_stack[-1].append(value_389)
                value_390 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_358, value_389)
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
                value_391 = local_t2p_l5953_c1b117d9aa_32
                value_392 = _Cell(value_391)
                _stmt_stack[-1].append(value_392)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_393 = local_t2p_l5951_32f6cdfae4_24
                        value_394 = _Cell(value_393)
                        _stmt_stack[-1].append(value_394)
                        value_395 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_394)
                        _stmt_stack[-1].append(value_395)
                        local_t2p_l5990_6864455e70_395 = value_395
                        _roots.scopes[-1].append(local_t2p_l5990_6864455e70_395)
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
                        value_397 = local_t2p_l5990_6864455e70_395
                        value_398 = _Cell(value_397)
                        _stmt_stack[-1].append(value_398)
                        value_399 = "get"
                        value_400 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_399,))
                        _stmt_stack[-1].append(value_400)
                        value_401 = _Cell(value_400)
                        _stmt_stack[-1].append(value_401)
                        value_402 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_398, value_401)
                        _stmt_stack[-1].append(value_402)
                        local_t2p_l5991_ba1745a247_402 = value_402
                        _roots.scopes[-1].append(local_t2p_l5991_ba1745a247_402)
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
                        value_404 = local_t2p_l5990_6864455e70_395
                        value_405 = _Cell(value_404)
                        _stmt_stack[-1].append(value_405)
                        value_406 = local_t2p_l5991_ba1745a247_402
                        value_407 = _Cell(value_406)
                        _stmt_stack[-1].append(value_407)
                        value_408 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_405, value_407)
                        _stmt_stack[-1].append(value_408)
                        local_t2p_l5992_682d954376_408 = value_408
                        _roots.scopes[-1].append(local_t2p_l5992_682d954376_408)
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
                    value_410 = local_t2p_l5992_682d954376_408
                    value_411 = _Cell(value_410)
                    _stmt_stack[-1].append(value_411)
                    value_412 = local_t2p_l5990_6864455e70_395
                    value_413 = _Cell(value_412)
                    _stmt_stack[-1].append(value_413)
                    value_414 = local_t2p_l5991_ba1745a247_402
                    value_415 = _Cell(value_414)
                    _stmt_stack[-1].append(value_415)
                    with _roots.heap.scope_context:
                        try:
                            value_416 = local_t2p_l5948_e11606c75f_12.get()
                            value_417 = _Cell(value_416)
                            value_418 = _Vector([value_417], 1)
                            local_t2p_l5993_170a2c99cc_418 = _roots.bind(_Cell(value_418))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_420 = _roots.keep(local_t2p_l5993_170a2c99cc_418)
                        value_421 = value_420
                    value_422 = _Cell(value_421)
                    _stmt_stack[-1].append(value_422)
                    value_423 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_411, value_413, value_415, value_422)
                    _stmt_stack[-1].append(value_423)
                    value_424 = value_423
                value_425 = _Cell(value_424)
                _stmt_stack[-1].append(value_425)
                value_426 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_392, value_425)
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
                        value_427 = local_t2p_l5953_c1b117d9aa_32
                        value_428 = _Cell(value_427)
                        _stmt_stack[-1].append(value_428)
                        value_429 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_428)
                        _stmt_stack[-1].append(value_429)
                        value_430 = _Cell(value_429)
                        _stmt_stack[-1].append(value_430)
                        with _roots.heap.scope_context:
                            try:
                                value_431 = 0.0
                                value_432 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_431,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_433 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_433)
                            value_434 = value_433
                        value_435 = _Cell(value_434)
                        _stmt_stack[-1].append(value_435)
                        value_436 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_430, value_435)
                        value_437 = not (value_436)
                        value_438 = value_437
                        value_439 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_438,))
                        _stmt_stack[-1].append(value_439)
                        local_t2p_l5994_4779b21388_439 = value_439
                        _roots.scopes[-1].append(local_t2p_l5994_4779b21388_439)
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
                    value_441 = local_t2p_l5994_4779b21388_439
                    value_442 = _Cell(value_441)
                    _stmt_stack[-1].append(value_442)
                    value_443 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_442)
                    if value_443:
                        value_445 = local_t2p_l5953_c1b117d9aa_32
                        value_446 = _Cell(value_445)
                        _stmt_stack[-1].append(value_446)
                        value_447 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_446)
                        _stmt_stack[-1].append(value_447)
                        value_448 = _Cell(value_447)
                        _stmt_stack[-1].append(value_448)
                        value_449 = _Cell("version")
                        _stmt_stack[-1].append(value_449)
                        value_450 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_448, value_449)
                        _stmt_stack[-1].append(value_450)
                        value_451 = _Cell(value_450)
                        _stmt_stack[-1].append(value_451)
                        value_452 = local_t2p_l5952_840c3d9e0c_28
                        value_453 = _Cell(value_452)
                        _stmt_stack[-1].append(value_453)
                        value_454 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_453)
                        _stmt_stack[-1].append(value_454)
                        value_455 = _Cell(value_454)
                        _stmt_stack[-1].append(value_455)
                        value_456 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_451, value_455)
                        value_457 = value_456
                        value_458 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_457,))
                        _stmt_stack[-1].append(value_458)
                        value_444 = value_458
                    else:
                        value_459 = local_t2p_l5994_4779b21388_439
                        value_444 = value_459
                    value_460 = _roots.keep(value_444)
                value_461 = _Cell(value_460)
                _stmt_stack[-1].append(value_461)
                value_462 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_461)
                if value_462:
                    _stmt_stack.append([])
                    try:
                        value_463 = local_t2p_l5953_c1b117d9aa_32
                        value_464 = _Cell(value_463)
                        _stmt_stack[-1].append(value_464)
                        value_465 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_464)
                        _stmt_stack[-1].append(value_465)
                        _roots.operands[0].append(value_465)
                        return value_465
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
                value_466 = local_t2p_l5954_b89a7905b2_36
                value_467 = _Cell(value_466)
                _stmt_stack[-1].append(value_467)
                value_468 = local_t2p_l5937_1c150fbd09_1.get()
                _stmt_stack[-1].append(value_468)
                value_469 = _Cell(value_468)
                _stmt_stack[-1].append(value_469)
                value_470 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_469)
                _stmt_stack[-1].append(value_470)
                value_471 = _Cell(value_470)
                _stmt_stack[-1].append(value_471)
                value_472 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_472)
                value_473 = _Cell(value_472)
                _stmt_stack[-1].append(value_473)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_474 = local_t2p_l5945_e8f89df80c_9.get()
                                local_t2p_l5995_0b4805409e_474 = value_474
                                _roots.scopes[-1].append(local_t2p_l5995_0b4805409e_474)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_476 = local_t2p_l5995_0b4805409e_474
                                value_477 = _Cell(value_476)
                                _stmt_stack[-1].append(value_477)
                                value_478 = "entriesOfSlot"
                                value_479 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_478,))
                                _stmt_stack[-1].append(value_479)
                                value_480 = _Cell(value_479)
                                _stmt_stack[-1].append(value_480)
                                value_481 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_477, value_480)
                                _stmt_stack[-1].append(value_481)
                                local_t2p_l5996_f062c9b08c_481 = value_481
                                _roots.scopes[-1].append(local_t2p_l5996_f062c9b08c_481)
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
                                value_483 = local_t2p_l5995_0b4805409e_474
                                value_484 = _Cell(value_483)
                                _stmt_stack[-1].append(value_484)
                                value_485 = local_t2p_l5996_f062c9b08c_481
                                value_486 = _Cell(value_485)
                                _stmt_stack[-1].append(value_486)
                                value_487 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_484, value_486)
                                _stmt_stack[-1].append(value_487)
                                local_t2p_l5997_1a80ab9b49_487 = value_487
                                _roots.scopes[-1].append(local_t2p_l5997_1a80ab9b49_487)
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
                            value_489 = local_t2p_l5997_1a80ab9b49_487
                            value_490 = _Cell(value_489)
                            _stmt_stack[-1].append(value_490)
                            value_491 = local_t2p_l5995_0b4805409e_474
                            value_492 = _Cell(value_491)
                            _stmt_stack[-1].append(value_492)
                            value_493 = local_t2p_l5996_f062c9b08c_481
                            value_494 = _Cell(value_493)
                            _stmt_stack[-1].append(value_494)
                            with _roots.heap.scope_context:
                                try:
                                    value_495 = local_t2p_l5946_8680263b58_10.get()
                                    value_496 = _Cell(value_495)
                                    value_497 = _Vector([value_496], 1)
                                    local_t2p_l5998_2e41904fb1_497 = _roots.bind(_Cell(value_497))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_499 = _roots.keep(local_t2p_l5998_2e41904fb1_497)
                                value_500 = value_499
                            value_501 = _Cell(value_500)
                            _stmt_stack[-1].append(value_501)
                            value_502 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_490, value_492, value_494, value_501)
                            _stmt_stack[-1].append(value_502)
                            value_503 = value_502
                        value_504 = _Cell(value_503)
                        _stmt_stack[-1].append(value_504)
                        value_505 = local_t2p_l5948_e11606c75f_12.get()
                        _stmt_stack[-1].append(value_505)
                        value_506 = _Cell(value_505)
                        _stmt_stack[-1].append(value_506)
                        value_507 = _roots.keep(_Vector([value_504, value_506], 2))
                        local_t2p_l5999_c18e8be443_507 = _roots.bind(_Cell(value_507))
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
                    value_509 = _roots.keep(local_t2p_l5999_c18e8be443_507)
                    value_510 = value_509
                value_511 = _Cell(value_510)
                _stmt_stack[-1].append(value_511)
                value_512 = _Cell("hocLayersFor")
                _stmt_stack[-1].append(value_512)
                value_513 = _Cell(True)
                _stmt_stack[-1].append(value_513)
                value_514 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_471, value_473, value_511, value_512, value_513)
                _stmt_stack[-1].append(value_514)
                value_515 = _Cell(value_514)
                _stmt_stack[-1].append(value_515)
                value_516 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_467, value_515)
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
                        value_517 = local_t2p_l5953_c1b117d9aa_32
                        value_518 = _Cell(value_517)
                        _stmt_stack[-1].append(value_518)
                        value_519 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_518)
                        _stmt_stack[-1].append(value_519)
                        value_520 = _Cell(value_519)
                        _stmt_stack[-1].append(value_520)
                        with _roots.heap.scope_context:
                            try:
                                value_521 = 0.0
                                value_522 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_521,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_523 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_523)
                            value_524 = value_523
                        value_525 = _Cell(value_524)
                        _stmt_stack[-1].append(value_525)
                        value_526 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_520, value_525)
                        value_527 = not (value_526)
                        value_528 = value_527
                        value_529 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_528,))
                        _stmt_stack[-1].append(value_529)
                        local_t2p_l6000_387b0aad9f_529 = value_529
                        _roots.scopes[-1].append(local_t2p_l6000_387b0aad9f_529)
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
                    value_531 = local_t2p_l6000_387b0aad9f_529
                    value_532 = _Cell(value_531)
                    _stmt_stack[-1].append(value_532)
                    value_533 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_532)
                    if value_533:
                        value_535 = local_t2p_l5940_eb0df4abe3_4.get()
                        _stmt_stack[-1].append(value_535)
                        value_536 = _Cell(value_535)
                        _stmt_stack[-1].append(value_536)
                        value_537 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_536)
                        _stmt_stack[-1].append(value_537)
                        value_538 = _Cell(value_537)
                        _stmt_stack[-1].append(value_538)
                        value_539 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_539)
                        value_540 = _Cell(value_539)
                        _stmt_stack[-1].append(value_540)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_541 = local_t2p_l5953_c1b117d9aa_32
                                value_542 = _Cell(value_541)
                                _stmt_stack[-1].append(value_542)
                                value_543 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_542)
                                _stmt_stack[-1].append(value_543)
                                value_544 = _Cell(value_543)
                                _stmt_stack[-1].append(value_544)
                                value_545 = _Cell("layers")
                                _stmt_stack[-1].append(value_545)
                                value_546 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_544, value_545)
                                _stmt_stack[-1].append(value_546)
                                value_547 = _Cell(value_546)
                                _stmt_stack[-1].append(value_547)
                                value_548 = local_t2p_l5954_b89a7905b2_36
                                value_549 = _Cell(value_548)
                                _stmt_stack[-1].append(value_549)
                                value_550 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_549)
                                _stmt_stack[-1].append(value_550)
                                value_551 = _Cell(value_550)
                                _stmt_stack[-1].append(value_551)
                                value_552 = _roots.keep(_Vector([value_547, value_551], 2))
                                local_t2p_l6001_2b2b2005b1_552 = _roots.bind(_Cell(value_552))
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
                            value_554 = _roots.keep(local_t2p_l6001_2b2b2005b1_552)
                            value_555 = value_554
                        value_556 = _Cell(value_555)
                        _stmt_stack[-1].append(value_556)
                        value_557 = _Cell("sameLayers")
                        _stmt_stack[-1].append(value_557)
                        value_558 = _Cell(True)
                        _stmt_stack[-1].append(value_558)
                        value_559 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_538, value_540, value_556, value_557, value_558)
                        _stmt_stack[-1].append(value_559)
                        value_534 = value_559
                    else:
                        value_560 = local_t2p_l6000_387b0aad9f_529
                        value_534 = value_560
                    value_561 = _roots.keep(value_534)
                value_562 = _Cell(value_561)
                _stmt_stack[-1].append(value_562)
                value_563 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_562)
                if value_563:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_564 = local_t2p_l5953_c1b117d9aa_32
                                value_565 = _Cell(value_564)
                                _stmt_stack[-1].append(value_565)
                                value_566 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_565)
                                _stmt_stack[-1].append(value_566)
                                local_t2p_l6002_05903301f3_566 = value_566
                                _roots.scopes[-1].append(local_t2p_l6002_05903301f3_566)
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
                                value_568 = "version"
                                value_569 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_568,))
                                local_t2p_l6003_af1e89a6e5_569 = value_569
                                _roots.scopes[-1].append(local_t2p_l6003_af1e89a6e5_569)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_571 = local_t2p_l5952_840c3d9e0c_28
                                    value_572 = _Cell(value_571)
                                    _stmt_stack[-1].append(value_572)
                                    value_573 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_572)
                                    _stmt_stack[-1].append(value_573)
                                    local_t2p_l6004_b6e5ba4ec0_573 = value_573
                                    _roots.scopes[-1].append(local_t2p_l6004_b6e5ba4ec0_573)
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
                                    value_575 = local_t2p_l6002_05903301f3_566
                                    value_576 = _Cell(value_575)
                                    _stmt_stack[-1].append(value_576)
                                    value_577 = local_t2p_l6003_af1e89a6e5_569
                                    value_578 = _Cell(value_577)
                                    _stmt_stack[-1].append(value_578)
                                    value_579 = local_t2p_l6004_b6e5ba4ec0_573
                                    value_580 = _Cell(value_579)
                                    _stmt_stack[-1].append(value_580)
                                    value_581 = _Cell(True)
                                    _stmt_stack[-1].append(value_581)
                                    value_582 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_576, value_578, value_580, value_581)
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
                                value_583 = local_t2p_l6004_b6e5ba4ec0_573
                                value_584 = value_583
                            value_585 = _roots.keep(value_584)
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
                        value_586 = local_t2p_l5953_c1b117d9aa_32
                        value_587 = _Cell(value_586)
                        _stmt_stack[-1].append(value_587)
                        value_588 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_587)
                        _stmt_stack[-1].append(value_588)
                        _roots.operands[0].append(value_588)
                        return value_588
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
                value_589 = local_t2p_l5955_4ddfcebb91_40
                value_590 = _Cell(value_589)
                _stmt_stack[-1].append(value_590)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_591 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_591)
                        local_t2p_l6005_6e8985bb74_591 = value_591
                        _roots.scopes[-1].append(local_t2p_l6005_6e8985bb74_591)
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
                        value_593 = local_t2p_l6005_6e8985bb74_591
                        value_594 = _Cell(value_593)
                        _stmt_stack[-1].append(value_594)
                        value_595 = _Cell("version")
                        _stmt_stack[-1].append(value_595)
                        value_596 = local_t2p_l5952_840c3d9e0c_28
                        value_597 = _Cell(value_596)
                        _stmt_stack[-1].append(value_597)
                        value_598 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_597)
                        _stmt_stack[-1].append(value_598)
                        value_599 = _Cell(value_598)
                        _stmt_stack[-1].append(value_599)
                        value_600 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_594, value_595, value_599)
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
                        value_601 = local_t2p_l6005_6e8985bb74_591
                        value_602 = _Cell(value_601)
                        _stmt_stack[-1].append(value_602)
                        value_603 = _Cell("layers")
                        _stmt_stack[-1].append(value_603)
                        value_604 = local_t2p_l5954_b89a7905b2_36
                        value_605 = _Cell(value_604)
                        _stmt_stack[-1].append(value_605)
                        value_606 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_605)
                        _stmt_stack[-1].append(value_606)
                        value_607 = _Cell(value_606)
                        _stmt_stack[-1].append(value_607)
                        value_608 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_602, value_603, value_607)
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
                        value_609 = local_t2p_l6005_6e8985bb74_591
                        value_610 = _Cell(value_609)
                        _stmt_stack[-1].append(value_610)
                        value_611 = _Cell("render")
                        _stmt_stack[-1].append(value_611)
                        value_612 = local_t2p_l5954_b89a7905b2_36
                        value_613 = _Cell(value_612)
                        _stmt_stack[-1].append(value_613)
                        value_614 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_613)
                        _stmt_stack[-1].append(value_614)
                        value_615 = _Cell(value_614)
                        _stmt_stack[-1].append(value_615)
                        value_616 = _Cell("length")
                        _stmt_stack[-1].append(value_616)
                        value_617 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_615, value_616)
                        _stmt_stack[-1].append(value_617)
                        value_618 = _Cell(value_617)
                        _stmt_stack[-1].append(value_618)
                        value_619 = 0.0
                        value_620 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_619,))
                        _stmt_stack[-1].append(value_620)
                        value_621 = _Cell(value_620)
                        _stmt_stack[-1].append(value_621)
                        value_622 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_618, value_621)
                        value_623 = value_622
                        value_624 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_623,))
                        _stmt_stack[-1].append(value_624)
                        value_625 = _Cell(value_624)
                        _stmt_stack[-1].append(value_625)
                        value_626 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_625)
                        if value_626:
                            value_628 = local_t2p_l5936_243fda5e1d_0.get()
                            _stmt_stack[-1].append(value_628)
                            value_629 = _Cell(value_628)
                            _stmt_stack[-1].append(value_629)
                            value_630 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_629)
                            _stmt_stack[-1].append(value_630)
                            value_627 = value_630
                        else:
                            value_631 = local_t2p_l5938_94d185ecb3_2.get()
                            _stmt_stack[-1].append(value_631)
                            value_632 = _Cell(value_631)
                            _stmt_stack[-1].append(value_632)
                            value_633 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_632)
                            _stmt_stack[-1].append(value_633)
                            value_634 = _Cell(value_633)
                            _stmt_stack[-1].append(value_634)
                            value_635 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_635)
                            value_636 = _Cell(value_635)
                            _stmt_stack[-1].append(value_636)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_637 = local_t2p_l5945_e8f89df80c_9.get()
                                    _stmt_stack[-1].append(value_637)
                                    value_638 = _Cell(value_637)
                                    _stmt_stack[-1].append(value_638)
                                    value_639 = local_t2p_l5946_8680263b58_10.get()
                                    _stmt_stack[-1].append(value_639)
                                    value_640 = _Cell(value_639)
                                    _stmt_stack[-1].append(value_640)
                                    value_641 = local_t2p_l5947_e9eead24cb_11.get()
                                    _stmt_stack[-1].append(value_641)
                                    value_642 = _Cell(value_641)
                                    _stmt_stack[-1].append(value_642)
                                    value_643 = local_t2p_l5954_b89a7905b2_36
                                    value_644 = _Cell(value_643)
                                    _stmt_stack[-1].append(value_644)
                                    value_645 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_644)
                                    _stmt_stack[-1].append(value_645)
                                    value_646 = _Cell(value_645)
                                    _stmt_stack[-1].append(value_646)
                                    value_647 = _roots.keep(_Vector([value_638, value_640, value_642, value_646], 4))
                                    local_t2p_l6006_895f9a9fa4_647 = _roots.bind(_Cell(value_647))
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
                                value_649 = _roots.keep(local_t2p_l6006_895f9a9fa4_647)
                                value_650 = value_649
                            value_651 = _Cell(value_650)
                            _stmt_stack[-1].append(value_651)
                            value_652 = _Cell("composeHocLayers")
                            _stmt_stack[-1].append(value_652)
                            value_653 = _Cell(True)
                            _stmt_stack[-1].append(value_653)
                            value_654 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_634, value_636, value_651, value_652, value_653)
                            _stmt_stack[-1].append(value_654)
                            value_627 = value_654
                        value_655 = _Cell(value_627)
                        _stmt_stack[-1].append(value_655)
                        value_656 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_610, value_611, value_655)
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
                    value_657 = local_t2p_l6005_6e8985bb74_591
                    value_658 = value_657
                value_659 = _Cell(value_658)
                _stmt_stack[-1].append(value_659)
                value_660 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_590, value_659)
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
                        value_661 = local_t2p_l5951_32f6cdfae4_24
                        value_662 = _Cell(value_661)
                        _stmt_stack[-1].append(value_662)
                        value_663 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_662)
                        _stmt_stack[-1].append(value_663)
                        local_t2p_l6007_a80bbbd98f_663 = value_663
                        _roots.scopes[-1].append(local_t2p_l6007_a80bbbd98f_663)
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
                        value_665 = local_t2p_l6007_a80bbbd98f_663
                        value_666 = _Cell(value_665)
                        _stmt_stack[-1].append(value_666)
                        value_667 = "set"
                        value_668 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_667,))
                        _stmt_stack[-1].append(value_668)
                        value_669 = _Cell(value_668)
                        _stmt_stack[-1].append(value_669)
                        value_670 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_666, value_669)
                        _stmt_stack[-1].append(value_670)
                        local_t2p_l6008_2d3cdf84aa_670 = value_670
                        _roots.scopes[-1].append(local_t2p_l6008_2d3cdf84aa_670)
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
                        value_672 = local_t2p_l6007_a80bbbd98f_663
                        value_673 = _Cell(value_672)
                        _stmt_stack[-1].append(value_673)
                        value_674 = local_t2p_l6008_2d3cdf84aa_670
                        value_675 = _Cell(value_674)
                        _stmt_stack[-1].append(value_675)
                        value_676 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_673, value_675)
                        _stmt_stack[-1].append(value_676)
                        local_t2p_l6009_91e220ed4b_676 = value_676
                        _roots.scopes[-1].append(local_t2p_l6009_91e220ed4b_676)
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
                    value_678 = local_t2p_l6009_91e220ed4b_676
                    value_679 = _Cell(value_678)
                    _stmt_stack[-1].append(value_679)
                    value_680 = local_t2p_l6007_a80bbbd98f_663
                    value_681 = _Cell(value_680)
                    _stmt_stack[-1].append(value_681)
                    value_682 = local_t2p_l6008_2d3cdf84aa_670
                    value_683 = _Cell(value_682)
                    _stmt_stack[-1].append(value_683)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_684 = local_t2p_l5948_e11606c75f_12.get()
                            _stmt_stack[-1].append(value_684)
                            value_685 = _Cell(value_684)
                            _stmt_stack[-1].append(value_685)
                            value_686 = local_t2p_l5955_4ddfcebb91_40
                            value_687 = _Cell(value_686)
                            _stmt_stack[-1].append(value_687)
                            value_688 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_687)
                            _stmt_stack[-1].append(value_688)
                            value_689 = _Cell(value_688)
                            _stmt_stack[-1].append(value_689)
                            value_690 = _roots.keep(_Vector([value_685, value_689], 2))
                            local_t2p_l6010_f7ad24fd0c_690 = _roots.bind(_Cell(value_690))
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
                        value_692 = _roots.keep(local_t2p_l6010_f7ad24fd0c_690)
                        value_693 = value_692
                    value_694 = _Cell(value_693)
                    _stmt_stack[-1].append(value_694)
                    value_695 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_679, value_681, value_683, value_694)
                    _stmt_stack[-1].append(value_695)
                    value_696 = value_695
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
                value_697 = local_t2p_l5955_4ddfcebb91_40
                value_698 = _Cell(value_697)
                _stmt_stack[-1].append(value_698)
                value_699 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_698)
                _stmt_stack[-1].append(value_699)
                _roots.operands[0].append(value_699)
                return value_699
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
                value_700 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_700)
                return value_700
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_59629____6a6ae2e45a = False
def fn_resource_0_mjs_t2p_call_59629____6a6ae2e45a(state, local_t2p_l6159_8880325b87_0, local_t2p_l6160_de78fdd05b_1, local_t2p_l6161_3c46e9e0bd_2, local_t2p_l6162_6ce971f5af_3, local_t2p_l6163_e1f99dd4f8_4, local_t2p_l6164_8ee3013b0f_5, local_t2p_l6165_a45539af59_6, local_t2p_l6166_8c8b711345_7, local_t2p_l6167_05c79c3579_8, local_t2p_l6168_48b7055b23_9, local_t2p_l6169_fe4f8a6a46_10, local_t2p_l6170_feaf94125f_11):
    "Generated function: fn_resource_0_mjs_t2p_call_59629____6a6ae2e45a"
    global _linked_fn_resource_0_mjs_t2p_call_59629____6a6ae2e45a, unit_508c2b477129, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_59629____6a6ae2e45a:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_59629____6a6ae2e45a = True
    with state._heap.frame(state, (local_t2p_l6159_8880325b87_0, local_t2p_l6160_de78fdd05b_1, local_t2p_l6161_3c46e9e0bd_2, local_t2p_l6162_6ce971f5af_3, local_t2p_l6163_e1f99dd4f8_4, local_t2p_l6164_8ee3013b0f_5, local_t2p_l6165_a45539af59_6, local_t2p_l6166_8c8b711345_7, local_t2p_l6167_05c79c3579_8, local_t2p_l6168_48b7055b23_9, local_t2p_l6169_fe4f8a6a46_10, local_t2p_l6170_feaf94125f_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l6159_8880325b87_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l6160_de78fdd05b_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l6161_3c46e9e0bd_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l6162_6ce971f5af_3.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l6163_e1f99dd4f8_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l6164_8ee3013b0f_5.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l6165_a45539af59_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l6166_8c8b711345_7.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l6170_feaf94125f_11.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l6167_05c79c3579_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l6168_48b7055b23_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l6170_feaf94125f_11.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(0.0)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l6170_feaf94125f_11.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(1.0)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l6170_feaf94125f_11.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(2.0)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_46, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_508c2b477129.fn_resource_0_mjs_t2p_fn_59629____6be330ddad(state, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_39, value_44, value_49)
                _stmt_stack[-1].append(value_50)
                _roots.operands[0].append(value_50)
                return value_50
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

_linked_fn_resource_0_mjs_t2p_fn_85028____e62940feb5 = False
def fn_resource_0_mjs_t2p_fn_85028____e62940feb5(state, local_t2p_l7289_51163837d7_0, local_t2p_l7290_b962b48705_1, local_t2p_l7291_e1b458a77f_2, local_t2p_l7292_43bbb305ee_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_85028____e62940feb5"
    global _linked_fn_resource_0_mjs_t2p_fn_85028____e62940feb5, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_85028____e62940feb5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_85028____e62940feb5 = True
    with state._heap.frame(state, (local_t2p_l7289_51163837d7_0, local_t2p_l7290_b962b48705_1, local_t2p_l7291_e1b458a77f_2, local_t2p_l7292_43bbb305ee_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l7289_51163837d7_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l7293_f44740e96b_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l7293_f44740e96b_7)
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
                        value_9 = local_t2p_l7293_f44740e96b_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "unmount"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l7294_83f6000f64_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l7294_83f6000f64_14)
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
                        value_16 = local_t2p_l7293_f44740e96b_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l7294_83f6000f64_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l7295_6a2dd1a181_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l7295_6a2dd1a181_20)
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
                    value_22 = local_t2p_l7295_6a2dd1a181_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l7293_f44740e96b_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l7294_83f6000f64_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        try:
                            value_28 = _Vector([], 0)
                            local_t2p_l7296_53d8086625_28 = _roots.bind(_Cell(value_28))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_30 = _roots.keep(local_t2p_l7296_53d8086625_28)
                        value_31 = value_30
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_23, value_25, value_27, value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = value_33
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
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_35)
                return value_35
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_20908____4574b68147 = False
def fn_resource_0_mjs_t2p_call_20908____4574b68147(state, local_t2p_l7447_2715c73919_0, local_t2p_l7448_557152ab7f_1, local_t2p_l7449_7755ebefec_2, local_t2p_l7450_d42bf9bcdd_3):
    "Generated function: fn_resource_0_mjs_t2p_call_20908____4574b68147"
    global _linked_fn_resource_0_mjs_t2p_call_20908____4574b68147, unit_8bbb157562b1, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_call_20908____4574b68147:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_call_20908____4574b68147 = True
    with state._heap.frame(state, (local_t2p_l7447_2715c73919_0, local_t2p_l7448_557152ab7f_1, local_t2p_l7449_7755ebefec_2, local_t2p_l7450_d42bf9bcdd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7450_d42bf9bcdd_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l7447_2715c73919_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l7448_557152ab7f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7450_d42bf9bcdd_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l7450_d42bf9bcdd_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_fn_20908____2c22d3959d(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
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

_linked_fn_resource_0_mjs_t2p_fn_21655____1cdf6bdf9f = False
def fn_resource_0_mjs_t2p_fn_21655____1cdf6bdf9f(state, local_t2p_l7451_91bf4d0743_0, local_t2p_l7452_663e6689e6_1, local_t2p_l7453_cba9a47d44_2, local_t2p_l7454_231733d3f2_3, local_t2p_l7455_42fb9f4f7a_4, local_t2p_l7456_eaf9096689_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_21655____1cdf6bdf9f"
    global _linked_fn_resource_0_mjs_t2p_fn_21655____1cdf6bdf9f, unit_3d0c4d3b503e, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_21655____1cdf6bdf9f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_21655____1cdf6bdf9f = True
    with state._heap.frame(state, (local_t2p_l7451_91bf4d0743_0, local_t2p_l7452_663e6689e6_1, local_t2p_l7453_cba9a47d44_2, local_t2p_l7454_231733d3f2_3, local_t2p_l7455_42fb9f4f7a_4, local_t2p_l7456_eaf9096689_5,)) as _roots:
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
                                value_7 = local_t2p_l7455_42fb9f4f7a_4.get()
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell(value_7)
                                _stmt_stack[-1].append(value_8)
                                value_9 = local_t2p_l7456_eaf9096689_5.get()
                                _stmt_stack[-1].append(value_9)
                                value_10 = _Cell(value_9)
                                _stmt_stack[-1].append(value_10)
                                value_11 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_8, value_10)
                                value_12 = value_11
                                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_12,))
                                _stmt_stack[-1].append(value_13)
                                local_t2p_l7457_070e103d41_13 = value_13
                                _roots.scopes[-1].append(local_t2p_l7457_070e103d41_13)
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
                            value_15 = local_t2p_l7457_070e103d41_13
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_16)
                            if value_17:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_19 = 0.0
                                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_19,))
                                        _stmt_stack[-1].append(value_20)
                                        value_21 = _Cell(value_20)
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = local_t2p_l7455_42fb9f4f7a_4.get()
                                        _stmt_stack[-1].append(value_22)
                                        value_23 = _Cell(value_22)
                                        _stmt_stack[-1].append(value_23)
                                        value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_21, value_23)
                                        value_25 = not (value_24)
                                        value_26 = value_25
                                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_26,))
                                        _stmt_stack[-1].append(value_27)
                                        local_t2p_l7458_f8ba01c54d_27 = value_27
                                        _roots.scopes[-1].append(local_t2p_l7458_f8ba01c54d_27)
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
                                    value_29 = local_t2p_l7458_f8ba01c54d_27
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_30)
                                    if value_31:
                                        value_33 = local_t2p_l7458_f8ba01c54d_27
                                        value_32 = value_33
                                    else:
                                        value_34 = 1.0
                                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_34,))
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = _Cell(value_35)
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = local_t2p_l7455_42fb9f4f7a_4.get()
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = _Cell(value_37)
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDivide_356788____212ad4ebae(state, value_36, value_38)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = _Cell(value_39)
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = 1.0
                                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_41,))
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = local_t2p_l7456_eaf9096689_5.get()
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = _Cell(value_44)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDivide_356788____212ad4ebae(state, value_43, value_45)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = _Cell(value_46)
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_40, value_47)
                                        value_49 = value_48
                                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_49,))
                                        _stmt_stack[-1].append(value_50)
                                        value_32 = value_50
                                    value_51 = _roots.keep(value_32)
                                value_18 = value_51
                            else:
                                value_52 = local_t2p_l7457_070e103d41_13
                                value_18 = value_52
                            value_53 = _roots.keep(value_18)
                        local_t2p_l7459_97e8b7cce6_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l7459_97e8b7cce6_53)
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
                    value_55 = local_t2p_l7459_97e8b7cce6_53
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_56)
                    if value_57:
                        value_59 = local_t2p_l7459_97e8b7cce6_53
                        value_58 = value_59
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_60 = local_t2p_l7455_42fb9f4f7a_4.get()
                                _stmt_stack[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = local_t2p_l7455_42fb9f4f7a_4.get()
                                _stmt_stack[-1].append(value_62)
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_61, value_63)
                                value_65 = not (value_64)
                                value_66 = value_65
                                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_66,))
                                _stmt_stack[-1].append(value_67)
                                local_t2p_l7460_2d0dc16a4d_67 = value_67
                                _roots.scopes[-1].append(local_t2p_l7460_2d0dc16a4d_67)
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
                            value_69 = local_t2p_l7460_2d0dc16a4d_67
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_70)
                            if value_71:
                                value_73 = local_t2p_l7456_eaf9096689_5.get()
                                _stmt_stack[-1].append(value_73)
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = local_t2p_l7456_eaf9096689_5.get()
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_74, value_76)
                                value_78 = not (value_77)
                                value_79 = value_78
                                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_79,))
                                _stmt_stack[-1].append(value_80)
                                value_72 = value_80
                            else:
                                value_81 = local_t2p_l7460_2d0dc16a4d_67
                                value_72 = value_81
                            value_82 = _roots.keep(value_72)
                        value_58 = value_82
                    value_83 = _roots.keep(value_58)
                _roots.operands[0].append(value_83)
                return value_83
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
                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_84)
                return value_84
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_26687____969028f737 = False
def fn_resource_0_mjs_t2p_call_26687____969028f737(state, local_t2p_l7860_569a3c4e97_0, local_t2p_l7861_05f8dc639c_1, local_t2p_l7862_72bc52c019_2, local_t2p_l7863_45f34bfa04_3):
    "Generated function: fn_resource_0_mjs_t2p_call_26687____969028f737"
    global _linked_fn_resource_0_mjs_t2p_call_26687____969028f737, unit_4c2ce7d21b60
    if not _linked_fn_resource_0_mjs_t2p_call_26687____969028f737:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        _linked_fn_resource_0_mjs_t2p_call_26687____969028f737 = True
    with state._heap.frame(state, (local_t2p_l7860_569a3c4e97_0, local_t2p_l7861_05f8dc639c_1, local_t2p_l7862_72bc52c019_2, local_t2p_l7863_45f34bfa04_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7863_45f34bfa04_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l7860_569a3c4e97_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l7861_05f8dc639c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_fn_26687____dec6d46ac4(state, value_6, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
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

_linked_fn_resource_0_mjs_t2p_fn_26712____9564dd826b = False
def fn_resource_0_mjs_t2p_fn_26712____9564dd826b(state, local_t2p_l7864_fb6ebf8664_0, local_t2p_l7865_80d40ba200_1, local_t2p_l7866_9299fa1265_2):
    "Generated function: fn_resource_0_mjs_t2p_fn_26712____9564dd826b"
    global _linked_fn_resource_0_mjs_t2p_fn_26712____9564dd826b, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_26712____9564dd826b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_26712____9564dd826b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l7864_fb6ebf8664_0, local_t2p_l7865_80d40ba200_1, local_t2p_l7866_9299fa1265_2, _leaf_result))

_linked_fn_resource_0_mjs_t2p_call_27962____c65b3f769a = False
def fn_resource_0_mjs_t2p_call_27962____c65b3f769a(state, local_t2p_l7901_d7417eb20c_0, local_t2p_l7902_1536b363cc_1, local_t2p_l7903_42d17b8e73_2, local_t2p_l7904_fd7ddf5c31_3, local_t2p_l7905_9136c67718_4, local_t2p_l7906_1f178b5a00_5, local_t2p_l7907_1ab6e3e26b_6, local_t2p_l7908_0821b12feb_7):
    "Generated function: fn_resource_0_mjs_t2p_call_27962____c65b3f769a"
    global _linked_fn_resource_0_mjs_t2p_call_27962____c65b3f769a, unit_2a4ff9200202, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_27962____c65b3f769a:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_27962____c65b3f769a = True
    with state._heap.frame(state, (local_t2p_l7901_d7417eb20c_0, local_t2p_l7902_1536b363cc_1, local_t2p_l7903_42d17b8e73_2, local_t2p_l7904_fd7ddf5c31_3, local_t2p_l7905_9136c67718_4, local_t2p_l7906_1f178b5a00_5, local_t2p_l7907_1ab6e3e26b_6, local_t2p_l7908_0821b12feb_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l7901_d7417eb20c_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7902_1536b363cc_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l7903_42d17b8e73_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l7904_fd7ddf5c31_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l7908_0821b12feb_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l7905_9136c67718_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l7906_1f178b5a00_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l7908_0821b12feb_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l7908_0821b12feb_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(1.0)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l7908_0821b12feb_7.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(2.0)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_2a4ff9200202.fn_resource_0_mjs_t2p_fn_27962____d9490144ed(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_27, value_32, value_37)
                _stmt_stack[-1].append(value_38)
                _roots.operands[0].append(value_38)
                return value_38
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

_linked_fn_resource_0_mjs_t2p_ctor_37026____6d7d899a96 = False
def fn_resource_0_mjs_t2p_ctor_37026____6d7d899a96(state, local_t2p_l7973_9765da5ed3_0, local_t2p_l7974_3afcfe0aa0_1, local_t2p_l7975_4ee0526cbd_2, local_t2p_l7976_d28c435a6c_3, local_t2p_l7977_5e2c080c85_4, local_t2p_l7978_e54892b66d_5, local_t2p_l7979_db1af7797d_6):
    "Generated function: fn_resource_0_mjs_t2p_ctor_37026____6d7d899a96"
    global _linked_fn_resource_0_mjs_t2p_ctor_37026____6d7d899a96, unit_51fda80c043a, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_ctor_37026____6d7d899a96:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_ctor_37026____6d7d899a96 = True
    with state._heap.frame(state, (local_t2p_l7973_9765da5ed3_0, local_t2p_l7974_3afcfe0aa0_1, local_t2p_l7975_4ee0526cbd_2, local_t2p_l7976_d28c435a6c_3, local_t2p_l7977_5e2c080c85_4, local_t2p_l7978_e54892b66d_5, local_t2p_l7979_db1af7797d_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l7977_5e2c080c85_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l7976_d28c435a6c_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l7978_e54892b66d_5.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l7973_9765da5ed3_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l7979_db1af7797d_6.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSuperConstructValueAt_9_1eef7aab2f(state, value_9, value_11, value_13, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l7976_d28c435a6c_3.value = value_20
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
                value_21 = local_t2p_l7976_d28c435a6c_3.get()
                _roots.operands[0].append(value_21)
                return value_21
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_method_37264____c37e154c29 = False
def fn_resource_0_mjs_t2p_method_37264____c37e154c29(state, local_t2p_l7993_bf1937c313_0, local_t2p_l7994_59a977bced_1, local_t2p_l7995_fbb1b99a87_2, local_t2p_l7996_b8614f8534_3, local_t2p_l7997_61c25222e7_4, local_t2p_l7998_f0fb535974_5):
    "Generated function: fn_resource_0_mjs_t2p_method_37264____c37e154c29"
    global _linked_fn_resource_0_mjs_t2p_method_37264____c37e154c29, unit_3d0c4d3b503e, unit_51fda80c043a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_37264____c37e154c29:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_37264____c37e154c29 = True
    with state._heap.frame(state, (local_t2p_l7993_bf1937c313_0, local_t2p_l7994_59a977bced_1, local_t2p_l7995_fbb1b99a87_2, local_t2p_l7996_b8614f8534_3, local_t2p_l7997_61c25222e7_4, local_t2p_l7998_f0fb535974_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l7998_f0fb535974_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l7995_fbb1b99a87_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_99045____bf6da7cd20(state, value_8, value_12)
                value_14 = value_13
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_14,))
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_16)
                if value_17:
                    value_19 = local_t2p_l7998_f0fb535974_5.get()
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell(value_19)
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell("original")
                    _stmt_stack[-1].append(value_21)
                    value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_20, value_21)
                    _stmt_stack[-1].append(value_22)
                    value_18 = value_22
                else:
                    value_23 = local_t2p_l7998_f0fb535974_5.get()
                    _stmt_stack[-1].append(value_23)
                    value_18 = value_23
                raise _Thrown("_exception_1aae260824799b", value_18, True)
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
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_24)
                raise _Return(value_24)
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

_linked_fn_resource_0_mjs_t2p_call_37474____a93e3191a5 = False
def fn_resource_0_mjs_t2p_call_37474____a93e3191a5(state, local_t2p_l8046_9ce1e99486_0, local_t2p_l8047_06e5ef0c0f_1, local_t2p_l8048_03f529ab2e_2, local_t2p_l8049_e5dd5883e7_3, local_t2p_l8050_81a0df839e_4, local_t2p_l8051_0a4b56c880_5, local_t2p_l8052_34b7fbb029_6, local_t2p_l8053_899a3befe5_7):
    "Generated function: fn_resource_0_mjs_t2p_call_37474____a93e3191a5"
    global _linked_fn_resource_0_mjs_t2p_call_37474____a93e3191a5, unit_2d3b924127bd, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_37474____a93e3191a5:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_37474____a93e3191a5 = True
    with state._heap.frame(state, (local_t2p_l8046_9ce1e99486_0, local_t2p_l8047_06e5ef0c0f_1, local_t2p_l8048_03f529ab2e_2, local_t2p_l8049_e5dd5883e7_3, local_t2p_l8050_81a0df839e_4, local_t2p_l8051_0a4b56c880_5, local_t2p_l8052_34b7fbb029_6, local_t2p_l8053_899a3befe5_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l8046_9ce1e99486_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l8047_06e5ef0c0f_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l8048_03f529ab2e_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l8049_e5dd5883e7_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l8050_81a0df839e_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l8052_34b7fbb029_6.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l8051_0a4b56c880_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l8053_899a3befe5_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_method_37474____32a1b8b076(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_27)
                _stmt_stack[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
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

_linked_fn_resource_0_mjs_t2p_ctor_37416____7aecddab6b = False
def fn_resource_0_mjs_t2p_ctor_37416____7aecddab6b(state, local_t2p_l8097_c4575fa6f0_0, local_t2p_l8098_68aabac2c5_1, local_t2p_l8099_2b9bded47b_2, local_t2p_l8100_d91bc0c403_3, local_t2p_l8101_ec8d4b30dd_4, local_t2p_l8102_84edcfc95d_5, local_t2p_l8103_aaef642f1c_6, local_t2p_l8104_fe5c5e87eb_7, local_t2p_l8105_e794fc8ffb_8):
    "Generated function: fn_resource_0_mjs_t2p_ctor_37416____7aecddab6b"
    global _linked_fn_resource_0_mjs_t2p_ctor_37416____7aecddab6b, unit_51fda80c043a, unit_73e301235121, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_ctor_37416____7aecddab6b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_ctor_37416____7aecddab6b = True
    with state._heap.frame(state, (local_t2p_l8097_c4575fa6f0_0, local_t2p_l8098_68aabac2c5_1, local_t2p_l8099_2b9bded47b_2, local_t2p_l8100_d91bc0c403_3, local_t2p_l8101_ec8d4b30dd_4, local_t2p_l8102_84edcfc95d_5, local_t2p_l8103_aaef642f1c_6, local_t2p_l8104_fe5c5e87eb_7, local_t2p_l8105_e794fc8ffb_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l8103_aaef642f1c_6.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l8102_84edcfc95d_5.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l8104_fe5c5e87eb_7.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8097_c4575fa6f0_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l8105_e794fc8ffb_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSuperConstructValueAt_9_1eef7aab2f(state, value_11, value_13, value_15, value_19, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l8102_84edcfc95d_5.value = value_22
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
                value_23 = local_t2p_l8102_84edcfc95d_5.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("state")
                _stmt_stack[-1].append(value_25)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l8106_2e00f4ab51_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l8106_2e00f4ab51_26)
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
                        value_28 = local_t2p_l8106_2e00f4ab51_26
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("failed")
                        _stmt_stack[-1].append(value_30)
                        value_31 = False
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_29, value_30, value_33)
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
                    value_35 = local_t2p_l8106_2e00f4ab51_26
                    value_36 = value_35
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_24, value_25, value_37)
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
                value_39 = local_t2p_l8102_84edcfc95d_5.get()
                _roots.operands[0].append(value_39)
                return value_39
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_method_38060____170c04d5d1 = False
def fn_resource_0_mjs_t2p_method_38060____170c04d5d1(state, local_t2p_l8124_db4b096e9b_0, local_t2p_l8125_fc8e1ef949_1, local_t2p_l8126_43ce076d81_2, local_t2p_l8127_59fe824234_3, local_t2p_l8128_3ea9d9f215_4, local_t2p_l8129_9b748db26f_5, local_t2p_l8130_c7e7499988_6):
    "Generated function: fn_resource_0_mjs_t2p_method_38060____170c04d5d1"
    global _linked_fn_resource_0_mjs_t2p_method_38060____170c04d5d1, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_method_38060____170c04d5d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_method_38060____170c04d5d1 = True
    with state._heap.frame(state, (local_t2p_l8124_db4b096e9b_0, local_t2p_l8125_fc8e1ef949_1, local_t2p_l8126_43ce076d81_2, local_t2p_l8127_59fe824234_3, local_t2p_l8128_3ea9d9f215_4, local_t2p_l8129_9b748db26f_5, local_t2p_l8130_c7e7499988_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8130_c7e7499988_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l8127_59fe824234_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_99045____bf6da7cd20(state, value_9, value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_17)
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l8130_c7e7499988_6.get()
                        _stmt_stack[-1].append(value_19)
                        raise _Thrown("_exception_1aae260824799b", value_19, True)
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
                    _stmt_stack.append([])
                    try:
                        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l8131_c192094978_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l8131_c192094978_20)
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
                        value_22 = local_t2p_l8131_c192094978_20
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("failed")
                        _stmt_stack[-1].append(value_24)
                        value_25 = True
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_25,))
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_23, value_24, value_27)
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
                    value_29 = local_t2p_l8131_c192094978_20
                    value_30 = value_29
                raise _Return(value_30)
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
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_31)
                raise _Return(value_31)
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

_linked_fn_resource_0_mjs_t2p_construct_38002____5d51c4e9a1 = False
def fn_resource_0_mjs_t2p_construct_38002____5d51c4e9a1(state, local_t2p_l8189_ab41a7b3b7_0, local_t2p_l8190_8298c5001a_1, local_t2p_l8191_97dc9190e5_2, local_t2p_l8192_77a9ed2941_3, local_t2p_l8193_53396318bb_4, local_t2p_l8194_60c22d6665_5, local_t2p_l8195_3ff67a1477_6, local_t2p_l8196_99195b8373_7):
    "Generated function: fn_resource_0_mjs_t2p_construct_38002____5d51c4e9a1"
    global _linked_fn_resource_0_mjs_t2p_construct_38002____5d51c4e9a1, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_construct_38002____5d51c4e9a1:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_construct_38002____5d51c4e9a1 = True
    with state._heap.frame(state, (local_t2p_l8189_ab41a7b3b7_0, local_t2p_l8190_8298c5001a_1, local_t2p_l8191_97dc9190e5_2, local_t2p_l8192_77a9ed2941_3, local_t2p_l8193_53396318bb_4, local_t2p_l8194_60c22d6665_5, local_t2p_l8195_3ff67a1477_6, local_t2p_l8196_99195b8373_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l8189_ab41a7b3b7_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l8190_8298c5001a_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l8191_97dc9190e5_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l8192_77a9ed2941_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l8194_60c22d6665_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l8193_53396318bb_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l8195_3ff67a1477_6.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l8196_99195b8373_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fbeb2080251a.fn_resource_0_mjs_t2p_ctor_38002____eb2cb38410(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24)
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

_linked_fn_resource_0_mjs_t2p_call_65068____49855d944a = False
def fn_resource_0_mjs_t2p_call_65068____49855d944a(state, local_t2p_l8218_d7067410e4_0, local_t2p_l8219_3824b3eebe_1, local_t2p_l8220_4a2231925f_2, local_t2p_l8221_d6c2360524_3, local_t2p_l8222_5fb02a4a3e_4, local_t2p_l8223_245bdf4cf6_5):
    "Generated function: fn_resource_0_mjs_t2p_call_65068____49855d944a"
    global _linked_fn_resource_0_mjs_t2p_call_65068____49855d944a, unit_891d62c5f64a
    if not _linked_fn_resource_0_mjs_t2p_call_65068____49855d944a:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        _linked_fn_resource_0_mjs_t2p_call_65068____49855d944a = True
    with state._heap.frame(state, (local_t2p_l8218_d7067410e4_0, local_t2p_l8219_3824b3eebe_1, local_t2p_l8220_4a2231925f_2, local_t2p_l8221_d6c2360524_3, local_t2p_l8222_5fb02a4a3e_4, local_t2p_l8223_245bdf4cf6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l8218_d7067410e4_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l8219_3824b3eebe_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l8223_245bdf4cf6_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l8220_4a2231925f_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l8221_d6c2360524_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_891d62c5f64a.fn_resource_0_mjs_t2p_fn_65068____c68762ae74(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_resource_0_mjs_t2p_fn_65654____d88c2ed969 = False
def fn_resource_0_mjs_t2p_fn_65654____d88c2ed969(state, local_t2p_l8301_1857a8a9d8_0, local_t2p_l8302_a046979d51_1, local_t2p_l8303_cd9c20319f_2, local_t2p_l8304_d892cfca38_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_65654____d88c2ed969"
    global _linked_fn_resource_0_mjs_t2p_fn_65654____d88c2ed969, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_65654____d88c2ed969:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_65654____d88c2ed969 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l8301_1857a8a9d8_0, local_t2p_l8302_a046979d51_1, local_t2p_l8303_cd9c20319f_2, local_t2p_l8304_d892cfca38_3, _leaf_result))

_linked_fn_resource_0_mjs_t2p_fn_66378____edc72db0b4 = False
def fn_resource_0_mjs_t2p_fn_66378____edc72db0b4(state, local_t2p_l8396_70242267e0_0, local_t2p_l8397_c2db23f11c_1, local_t2p_l8398_92fe843805_2, local_t2p_l8399_cf623b5bb4_3, local_t2p_l8400_50cfaf698a_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_66378____edc72db0b4"
    global _linked_fn_resource_0_mjs_t2p_fn_66378____edc72db0b4, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_66378____edc72db0b4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_66378____edc72db0b4 = True
    with state._heap.frame(state, (local_t2p_l8396_70242267e0_0, local_t2p_l8397_c2db23f11c_1, local_t2p_l8398_92fe843805_2, local_t2p_l8399_cf623b5bb4_3, local_t2p_l8400_50cfaf698a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l8397_c2db23f11c_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                _stmt_stack[-1].append(value_8)
                raise _Thrown("_exception_1aae260824799b", value_8, True)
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
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_9)
                raise _Return(value_9)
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

_linked_fn_resource_0_mjs_t2p_method_69690____de82fd5806 = False
def fn_resource_0_mjs_t2p_method_69690____de82fd5806(state, local_t2p_l9203_4d4bd5fe7e_0, local_t2p_l9204_396033fbe9_1, local_t2p_l9205_dd642022c7_2, local_t2p_l9206_e58c0e8821_3, local_t2p_l9207_9220ef5ca9_4, local_t2p_l9208_bb8347f911_5, local_t2p_l9209_513bce0959_6, local_t2p_l9210_d2aefce047_7, local_t2p_l9211_728e3372b1_8, local_t2p_l9212_7c605aa9b3_9, local_t2p_l9213_9ce6fabd6a_10, local_t2p_l9214_434e83b2c8_11):
    "Generated function: fn_resource_0_mjs_t2p_method_69690____de82fd5806"
    global _linked_fn_resource_0_mjs_t2p_method_69690____de82fd5806, unit_232313f05355, unit_3d0c4d3b503e, unit_48257737a064, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_69690____de82fd5806:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_69690____de82fd5806 = True
    with state._heap.frame(state, (local_t2p_l9203_4d4bd5fe7e_0, local_t2p_l9204_396033fbe9_1, local_t2p_l9205_dd642022c7_2, local_t2p_l9206_e58c0e8821_3, local_t2p_l9207_9220ef5ca9_4, local_t2p_l9208_bb8347f911_5, local_t2p_l9209_513bce0959_6, local_t2p_l9210_d2aefce047_7, local_t2p_l9211_728e3372b1_8, local_t2p_l9212_7c605aa9b3_9, local_t2p_l9213_9ce6fabd6a_10, local_t2p_l9214_434e83b2c8_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = _Cell("registrant")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l9215_558c680b41_15 = value_15
                _roots.scopes[-1].append(local_t2p_l9215_558c680b41_15)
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
                value_17 = _Cell("erased")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l9216_9ccb021fbf_19 = value_19
                _roots.scopes[-1].append(local_t2p_l9216_9ccb021fbf_19)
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
                value_21 = _Cell("dispose")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l9217_16caf90fe6_23 = value_23
                _roots.scopes[-1].append(local_t2p_l9217_16caf90fe6_23)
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
                value_25 = _Cell("definition")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(False)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                local_t2p_l9218_89beddb69b_27 = value_27
                _roots.scopes[-1].append(local_t2p_l9218_89beddb69b_27)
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
                value_29 = _Cell("disposed")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(True)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l9219_030521e77e_31 = value_31
                _roots.scopes[-1].append(local_t2p_l9219_030521e77e_31)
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
                value_33 = local_t2p_l9215_558c680b41_15
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l9211_728e3372b1_8.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("ctx")
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_36, value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell("fiber")
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_39, value_40)
                        _stmt_stack[-1].append(value_41)
                        local_t2p_l9220_635e064023_41 = value_41
                        _roots.scopes[-1].append(local_t2p_l9220_635e064023_41)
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
                    value_43 = local_t2p_l9220_635e064023_41
                    value_44 = value_43.tag
                    value_45 = value_44 == 0
                    value_46 = value_45
                    if not value_45:
                        value_47 = local_t2p_l9220_635e064023_41
                        value_48 = value_47.tag
                        value_49 = value_48 == 1
                        value_46 = value_49
                    if value_46:
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_51)
                        value_50 = value_51
                    else:
                        value_52 = local_t2p_l9220_635e064023_41
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell("name")
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_53, value_54)
                        _stmt_stack[-1].append(value_55)
                        value_50 = value_55
                    value_56 = _roots.keep(value_50)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_34, value_57)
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
                value_59 = local_t2p_l9216_9ccb021fbf_19
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_61)
                        local_t2p_l9221_0fc4bb2dcc_61 = value_61
                        _roots.scopes[-1].append(local_t2p_l9221_0fc4bb2dcc_61)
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
                        value_63 = local_t2p_l9221_0fc4bb2dcc_61
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l9213_9ce6fabd6a_10.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_64, value_66)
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
                        value_68 = local_t2p_l9221_0fc4bb2dcc_61
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l9215_558c680b41_15
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        with _roots.heap.scope_context:
                            try:
                                value_74 = 0.0
                                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_74,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_76)
                            value_77 = value_76
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_73, value_78)
                        value_80 = value_79
                        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_80,))
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_82)
                        if value_83:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_85 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_85)
                                    local_t2p_l9222_6164ecb3ef_85 = value_85
                                    _roots.scopes[-1].append(local_t2p_l9222_6164ecb3ef_85)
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
                                value_87 = local_t2p_l9222_6164ecb3ef_85
                                value_88 = value_87
                            value_84 = value_88
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_89 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_89)
                                    local_t2p_l9223_add4e3c8c9_89 = value_89
                                    _roots.scopes[-1].append(local_t2p_l9223_add4e3c8c9_89)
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
                                    value_91 = local_t2p_l9223_add4e3c8c9_89
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell("registrant")
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = local_t2p_l9215_558c680b41_15
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_92, value_93, value_97)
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
                                value_99 = local_t2p_l9223_add4e3c8c9_89
                                value_100 = value_99
                            value_84 = value_100
                        value_101 = _Cell(value_84)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_69, value_101)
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
                        value_103 = local_t2p_l9221_0fc4bb2dcc_61
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell("module")
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l9208_bb8347f911_5.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_112 = local_t2p_l9211_728e3372b1_8.get()
                                _stmt_stack[-1].append(value_112)
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = _Cell("ctx")
                                _stmt_stack[-1].append(value_114)
                                value_115 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_113, value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = _roots.keep(_Vector([value_116], 1))
                                local_t2p_l9224_d414c61294_117 = _roots.bind(_Cell(value_117))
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
                            value_119 = _roots.keep(local_t2p_l9224_d414c61294_117)
                            value_120 = value_119
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell("entryName")
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(True)
                        _stmt_stack[-1].append(value_123)
                        value_124 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_109, value_111, value_121, value_122, value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_104, value_105, value_125)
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
                    value_127 = local_t2p_l9221_0fc4bb2dcc_61
                    value_128 = value_127
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_60, value_129)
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
                value_131 = local_t2p_l9217_16caf90fe6_23
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_133 = local_t2p_l9211_728e3372b1_8.get()
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell("_core")
                        _stmt_stack[-1].append(value_135)
                        value_136 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_134, value_135)
                        _stmt_stack[-1].append(value_136)
                        local_t2p_l9225_37ca09db07_136 = value_136
                        _roots.scopes[-1].append(local_t2p_l9225_37ca09db07_136)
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
                        value_138 = local_t2p_l9225_37ca09db07_136
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = "registerFactory"
                        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_140,))
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_139, value_142)
                        _stmt_stack[-1].append(value_143)
                        local_t2p_l9226_552d994331_143 = value_143
                        _roots.scopes[-1].append(local_t2p_l9226_552d994331_143)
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
                        value_145 = local_t2p_l9225_37ca09db07_136
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = local_t2p_l9226_552d994331_143
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_146, value_148)
                        _stmt_stack[-1].append(value_149)
                        local_t2p_l9227_a8dac0cd49_149 = value_149
                        _roots.scopes[-1].append(local_t2p_l9227_a8dac0cd49_149)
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
                    value_151 = local_t2p_l9227_a8dac0cd49_149
                    value_152 = _Cell(value_151)
                    _stmt_stack[-1].append(value_152)
                    value_153 = local_t2p_l9225_37ca09db07_136
                    value_154 = _Cell(value_153)
                    _stmt_stack[-1].append(value_154)
                    value_155 = local_t2p_l9226_552d994331_143
                    value_156 = _Cell(value_155)
                    _stmt_stack[-1].append(value_156)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_157 = local_t2p_l9216_9ccb021fbf_19
                            value_158 = _Cell(value_157)
                            _stmt_stack[-1].append(value_158)
                            value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158)
                            _stmt_stack[-1].append(value_159)
                            value_160 = _Cell(value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = local_t2p_l9214_434e83b2c8_11.get()
                            _stmt_stack[-1].append(value_161)
                            value_162 = _Cell(value_161)
                            _stmt_stack[-1].append(value_162)
                            value_163 = _roots.keep(_Vector([value_160, value_162], 2))
                            local_t2p_l9228_149bbefd0a_163 = _roots.bind(_Cell(value_163))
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
                        value_165 = _roots.keep(local_t2p_l9228_149bbefd0a_163)
                        value_166 = value_165
                    value_167 = _Cell(value_166)
                    _stmt_stack[-1].append(value_167)
                    value_168 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_152, value_154, value_156, value_167)
                    _stmt_stack[-1].append(value_168)
                    value_169 = value_168
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_132, value_170)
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
                value_172 = local_t2p_l9218_89beddb69b_27
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_174 = local_t2p_l9211_728e3372b1_8.get()
                        _stmt_stack[-1].append(value_174)
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell("_core")
                        _stmt_stack[-1].append(value_176)
                        value_177 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_175, value_176)
                        _stmt_stack[-1].append(value_177)
                        local_t2p_l9229_de2a61dc92_177 = value_177
                        _roots.scopes[-1].append(local_t2p_l9229_de2a61dc92_177)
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
                        value_179 = local_t2p_l9229_de2a61dc92_177
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = "factory"
                        value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_181,))
                        _stmt_stack[-1].append(value_182)
                        value_183 = _Cell(value_182)
                        _stmt_stack[-1].append(value_183)
                        value_184 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_180, value_183)
                        _stmt_stack[-1].append(value_184)
                        local_t2p_l9230_27eb8822a8_184 = value_184
                        _roots.scopes[-1].append(local_t2p_l9230_27eb8822a8_184)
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
                        value_186 = local_t2p_l9229_de2a61dc92_177
                        value_187 = _Cell(value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = local_t2p_l9230_27eb8822a8_184
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_187, value_189)
                        _stmt_stack[-1].append(value_190)
                        local_t2p_l9231_81517b706f_190 = value_190
                        _roots.scopes[-1].append(local_t2p_l9231_81517b706f_190)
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
                    value_192 = local_t2p_l9231_81517b706f_190
                    value_193 = _Cell(value_192)
                    _stmt_stack[-1].append(value_193)
                    value_194 = local_t2p_l9229_de2a61dc92_177
                    value_195 = _Cell(value_194)
                    _stmt_stack[-1].append(value_195)
                    value_196 = local_t2p_l9230_27eb8822a8_184
                    value_197 = _Cell(value_196)
                    _stmt_stack[-1].append(value_197)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_198 = local_t2p_l9213_9ce6fabd6a_10.get()
                            _stmt_stack[-1].append(value_198)
                            value_199 = _Cell(value_198)
                            _stmt_stack[-1].append(value_199)
                            value_200 = _Cell("name")
                            _stmt_stack[-1].append(value_200)
                            value_201 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_199, value_200)
                            _stmt_stack[-1].append(value_201)
                            value_202 = _Cell(value_201)
                            _stmt_stack[-1].append(value_202)
                            value_203 = _roots.keep(_Vector([value_202], 1))
                            local_t2p_l9232_6562acc677_203 = _roots.bind(_Cell(value_203))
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
                        value_205 = _roots.keep(local_t2p_l9232_6562acc677_203)
                        value_206 = value_205
                    value_207 = _Cell(value_206)
                    _stmt_stack[-1].append(value_207)
                    value_208 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_193, value_195, value_197, value_207)
                    _stmt_stack[-1].append(value_208)
                    value_209 = value_208
                value_210 = _Cell(value_209)
                _stmt_stack[-1].append(value_210)
                value_211 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_173, value_210)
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
                value_212 = local_t2p_l9218_89beddb69b_27
                value_213 = _Cell(value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = _Cell(value_214)
                _stmt_stack[-1].append(value_215)
                with _roots.heap.scope_context:
                    try:
                        value_216 = 0.0
                        value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_216,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_218)
                    value_219 = value_218
                value_220 = _Cell(value_219)
                _stmt_stack[-1].append(value_220)
                value_221 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_215, value_220)
                value_222 = value_221
                value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_222,))
                _stmt_stack[-1].append(value_223)
                value_224 = _Cell(value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_224)
                if value_225:
                    _stmt_stack.append([])
                    try:
                        value_226 = _Cell("Error")
                        _stmt_stack[-1].append(value_226)
                        value_227 = _Cell(True)
                        _stmt_stack[-1].append(value_227)
                        value_228 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_226, value_227)
                        _stmt_stack[-1].append(value_228)
                        value_229 = _Cell(value_228)
                        _stmt_stack[-1].append(value_229)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_230 = local_t2p_l9213_9ce6fabd6a_10.get()
                                _stmt_stack[-1].append(value_230)
                                value_231 = _Cell(value_230)
                                _stmt_stack[-1].append(value_231)
                                value_232 = _Cell("name")
                                _stmt_stack[-1].append(value_232)
                                value_233 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_231, value_232)
                                _stmt_stack[-1].append(value_233)
                                value_234 = _Cell(value_233)
                                _stmt_stack[-1].append(value_234)
                                value_235 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_234)
                                value_236 = value_235 + "\" disappeared during registration"
                                value_237 = "slot factory \"" + value_236
                                value_238 = value_237
                                value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_238,))
                                _stmt_stack[-1].append(value_239)
                                value_240 = _Cell(value_239)
                                _stmt_stack[-1].append(value_240)
                                value_241 = _roots.keep(_Vector([value_240], 1))
                                local_t2p_l9233_8b3f6a0b9a_241 = _roots.bind(_Cell(value_241))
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
                            value_243 = _roots.keep(local_t2p_l9233_8b3f6a0b9a_241)
                            value_244 = value_243
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        value_246 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_229, value_245)
                        _stmt_stack[-1].append(value_246)
                        raise _Thrown("_exception_1aae260824799b", value_246, True)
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_247 = local_t2p_l9218_89beddb69b_27
                        value_248 = _Cell(value_247)
                        _stmt_stack[-1].append(value_248)
                        value_249 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_248)
                        _stmt_stack[-1].append(value_249)
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        value_251 = _Cell("store")
                        _stmt_stack[-1].append(value_251)
                        value_252 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_250, value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = _Cell(value_252)
                        _stmt_stack[-1].append(value_253)
                        with _roots.heap.scope_context:
                            try:
                                value_254 = 0.0
                                value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_254,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_256)
                            value_257 = value_256
                        value_258 = _Cell(value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_253, value_258)
                        value_260 = not (value_259)
                        value_261 = value_260
                        value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_261,))
                        _stmt_stack[-1].append(value_262)
                        local_t2p_l9234_e4a12f1257_262 = value_262
                        _roots.scopes[-1].append(local_t2p_l9234_e4a12f1257_262)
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
                    value_264 = local_t2p_l9234_e4a12f1257_262
                    value_265 = _Cell(value_264)
                    _stmt_stack[-1].append(value_265)
                    value_266 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_265)
                    if value_266:
                        value_268 = local_t2p_l9218_89beddb69b_27
                        value_269 = _Cell(value_268)
                        _stmt_stack[-1].append(value_269)
                        value_270 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_269)
                        _stmt_stack[-1].append(value_270)
                        value_271 = _Cell(value_270)
                        _stmt_stack[-1].append(value_271)
                        value_272 = _Cell("store")
                        _stmt_stack[-1].append(value_272)
                        value_273 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_271, value_272)
                        _stmt_stack[-1].append(value_273)
                        value_274 = _Cell(value_273)
                        _stmt_stack[-1].append(value_274)
                        value_275 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_129009____7c55b82138(state, value_274)
                        value_276 = value_275
                        value_277 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_276,))
                        _stmt_stack[-1].append(value_277)
                        value_278 = _Cell(value_277)
                        _stmt_stack[-1].append(value_278)
                        value_279 = "function"
                        value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_279,))
                        _stmt_stack[-1].append(value_280)
                        value_281 = _Cell(value_280)
                        _stmt_stack[-1].append(value_281)
                        value_282 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_278, value_281)
                        value_283 = not (value_282)
                        value_284 = value_283
                        value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_284,))
                        _stmt_stack[-1].append(value_285)
                        value_267 = value_285
                    else:
                        value_286 = local_t2p_l9234_e4a12f1257_262
                        value_267 = value_286
                    value_287 = _roots.keep(value_267)
                value_288 = _Cell(value_287)
                _stmt_stack[-1].append(value_288)
                value_289 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_288)
                if value_289:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_290 = local_t2p_l9211_728e3372b1_8.get()
                                local_t2p_l9235_36e0e83286_290 = value_290
                                _roots.scopes[-1].append(local_t2p_l9235_36e0e83286_290)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_292 = local_t2p_l9235_36e0e83286_290
                                value_293 = _Cell(value_292)
                                _stmt_stack[-1].append(value_293)
                                value_294 = "_acquire"
                                value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_294,))
                                _stmt_stack[-1].append(value_295)
                                value_296 = _Cell(value_295)
                                _stmt_stack[-1].append(value_296)
                                value_297 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_293, value_296)
                                _stmt_stack[-1].append(value_297)
                                local_t2p_l9236_ba7b8f3c57_297 = value_297
                                _roots.scopes[-1].append(local_t2p_l9236_ba7b8f3c57_297)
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
                                value_299 = local_t2p_l9235_36e0e83286_290
                                value_300 = _Cell(value_299)
                                _stmt_stack[-1].append(value_300)
                                value_301 = local_t2p_l9236_ba7b8f3c57_297
                                value_302 = _Cell(value_301)
                                _stmt_stack[-1].append(value_302)
                                value_303 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_300, value_302)
                                _stmt_stack[-1].append(value_303)
                                local_t2p_l9237_de426cfa2a_303 = value_303
                                _roots.scopes[-1].append(local_t2p_l9237_de426cfa2a_303)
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
                            value_305 = local_t2p_l9237_de426cfa2a_303
                            value_306 = _Cell(value_305)
                            _stmt_stack[-1].append(value_306)
                            value_307 = local_t2p_l9235_36e0e83286_290
                            value_308 = _Cell(value_307)
                            _stmt_stack[-1].append(value_308)
                            value_309 = local_t2p_l9236_ba7b8f3c57_297
                            value_310 = _Cell(value_309)
                            _stmt_stack[-1].append(value_310)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_311 = local_t2p_l9218_89beddb69b_27
                                    value_312 = _Cell(value_311)
                                    _stmt_stack[-1].append(value_312)
                                    value_313 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_312)
                                    _stmt_stack[-1].append(value_313)
                                    value_314 = _Cell(value_313)
                                    _stmt_stack[-1].append(value_314)
                                    value_315 = _Cell("store")
                                    _stmt_stack[-1].append(value_315)
                                    value_316 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_314, value_315)
                                    _stmt_stack[-1].append(value_316)
                                    value_317 = _Cell(value_316)
                                    _stmt_stack[-1].append(value_317)
                                    value_318 = local_t2p_l9218_89beddb69b_27
                                    value_319 = _Cell(value_318)
                                    _stmt_stack[-1].append(value_319)
                                    value_320 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_319)
                                    _stmt_stack[-1].append(value_320)
                                    value_321 = _Cell(value_320)
                                    _stmt_stack[-1].append(value_321)
                                    value_322 = _Cell("scope")
                                    _stmt_stack[-1].append(value_322)
                                    value_323 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_321, value_322)
                                    _stmt_stack[-1].append(value_323)
                                    value_324 = _Cell(value_323)
                                    _stmt_stack[-1].append(value_324)
                                    value_325 = _roots.keep(_Vector([value_317, value_324], 2))
                                    local_t2p_l9238_c84f76c681_325 = _roots.bind(_Cell(value_325))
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
                                value_327 = _roots.keep(local_t2p_l9238_c84f76c681_325)
                                value_328 = value_327
                            value_329 = _Cell(value_328)
                            _stmt_stack[-1].append(value_329)
                            value_330 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_306, value_308, value_310, value_329)
                            _stmt_stack[-1].append(value_330)
                            value_331 = value_330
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
                    with _roots.heap.statement_context:
                        value_332 = local_t2p_l9218_89beddb69b_27
                        value_333 = _Cell(value_332)
                        _stmt_stack[-1].append(value_333)
                        value_334 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = _Cell(value_334)
                        _stmt_stack[-1].append(value_335)
                        value_336 = _Cell("store")
                        _stmt_stack[-1].append(value_336)
                        value_337 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_335, value_336)
                        _stmt_stack[-1].append(value_337)
                        value_338 = _Cell(value_337)
                        _stmt_stack[-1].append(value_338)
                        value_339 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_129009____7c55b82138(state, value_338)
                        value_340 = value_339
                        value_341 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_340,))
                        _stmt_stack[-1].append(value_341)
                        value_342 = _Cell(value_341)
                        _stmt_stack[-1].append(value_342)
                        value_343 = "function"
                        value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_343,))
                        _stmt_stack[-1].append(value_344)
                        value_345 = _Cell(value_344)
                        _stmt_stack[-1].append(value_345)
                        value_346 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_342, value_345)
                        value_347 = value_346
                        value_348 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_347,))
                        _stmt_stack[-1].append(value_348)
                        value_349 = _Cell(value_348)
                        _stmt_stack[-1].append(value_349)
                        value_350 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_349)
                        if value_350:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_351 = local_t2p_l9211_728e3372b1_8.get()
                                        _stmt_stack[-1].append(value_351)
                                        value_352 = _Cell(value_351)
                                        _stmt_stack[-1].append(value_352)
                                        value_353 = _Cell("_factoryStores")
                                        _stmt_stack[-1].append(value_353)
                                        value_354 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_352, value_353)
                                        _stmt_stack[-1].append(value_354)
                                        local_t2p_l9239_0d8b30be85_354 = value_354
                                        _roots.scopes[-1].append(local_t2p_l9239_0d8b30be85_354)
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
                                        value_356 = local_t2p_l9239_0d8b30be85_354
                                        value_357 = _Cell(value_356)
                                        _stmt_stack[-1].append(value_357)
                                        value_358 = "set"
                                        value_359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_358,))
                                        _stmt_stack[-1].append(value_359)
                                        value_360 = _Cell(value_359)
                                        _stmt_stack[-1].append(value_360)
                                        value_361 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_357, value_360)
                                        _stmt_stack[-1].append(value_361)
                                        local_t2p_l9240_c475f27ae3_361 = value_361
                                        _roots.scopes[-1].append(local_t2p_l9240_c475f27ae3_361)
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
                                        value_363 = local_t2p_l9239_0d8b30be85_354
                                        value_364 = _Cell(value_363)
                                        _stmt_stack[-1].append(value_364)
                                        value_365 = local_t2p_l9240_c475f27ae3_361
                                        value_366 = _Cell(value_365)
                                        _stmt_stack[-1].append(value_366)
                                        value_367 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_364, value_366)
                                        _stmt_stack[-1].append(value_367)
                                        local_t2p_l9241_8c8ea00829_367 = value_367
                                        _roots.scopes[-1].append(local_t2p_l9241_8c8ea00829_367)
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
                                    value_369 = local_t2p_l9241_8c8ea00829_367
                                    value_370 = _Cell(value_369)
                                    _stmt_stack[-1].append(value_370)
                                    value_371 = local_t2p_l9239_0d8b30be85_354
                                    value_372 = _Cell(value_371)
                                    _stmt_stack[-1].append(value_372)
                                    value_373 = local_t2p_l9240_c475f27ae3_361
                                    value_374 = _Cell(value_373)
                                    _stmt_stack[-1].append(value_374)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_375 = local_t2p_l9218_89beddb69b_27
                                            value_376 = _Cell(value_375)
                                            _stmt_stack[-1].append(value_376)
                                            value_377 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_376)
                                            _stmt_stack[-1].append(value_377)
                                            value_378 = _Cell(value_377)
                                            _stmt_stack[-1].append(value_378)
                                            def value_379():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_380 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                        _stmt_stack[-1].append(value_380)
                                                        local_t2p_l9242_00d4986395_380 = value_380
                                                        _roots.scopes[-1].append(local_t2p_l9242_00d4986395_380)
                                                    with _roots.heap.statement_context:
                                                        value_382 = local_t2p_l9242_00d4986395_380
                                                        value_383 = _Cell(value_382)
                                                        _stmt_stack[-1].append(value_383)
                                                        value_384 = _Cell("occurrences")
                                                        _stmt_stack[-1].append(value_384)
                                                        value_385 = _Cell("WeakMap")
                                                        _stmt_stack[-1].append(value_385)
                                                        value_386 = _Cell(True)
                                                        _stmt_stack[-1].append(value_386)
                                                        value_387 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_385, value_386)
                                                        _stmt_stack[-1].append(value_387)
                                                        value_388 = _Cell(value_387)
                                                        _stmt_stack[-1].append(value_388)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_389 = _Vector([], 0)
                                                                local_t2p_l9243_f998fa8cb6_389 = _roots.bind(_Cell(value_389))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_391 = _roots.keep(local_t2p_l9243_f998fa8cb6_389)
                                                            value_392 = value_391
                                                        value_393 = _Cell(value_392)
                                                        _stmt_stack[-1].append(value_393)
                                                        value_394 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_388, value_393)
                                                        _stmt_stack[-1].append(value_394)
                                                        value_395 = _Cell(value_394)
                                                        _stmt_stack[-1].append(value_395)
                                                        value_396 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_383, value_384, value_395)
                                                    with _roots.heap.statement_context:
                                                        value_397 = local_t2p_l9242_00d4986395_380
                                                        value_398 = _Cell(value_397)
                                                        _stmt_stack[-1].append(value_398)
                                                        value_399 = _Cell("mounted")
                                                        _stmt_stack[-1].append(value_399)
                                                        value_400 = _Cell("Map")
                                                        _stmt_stack[-1].append(value_400)
                                                        value_401 = _Cell(True)
                                                        _stmt_stack[-1].append(value_401)
                                                        value_402 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_400, value_401)
                                                        _stmt_stack[-1].append(value_402)
                                                        value_403 = _Cell(value_402)
                                                        _stmt_stack[-1].append(value_403)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_404 = _Vector([], 0)
                                                                local_t2p_l9244_15571a8d21_404 = _roots.bind(_Cell(value_404))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_406 = _roots.keep(local_t2p_l9244_15571a8d21_404)
                                                            value_407 = value_406
                                                        value_408 = _Cell(value_407)
                                                        _stmt_stack[-1].append(value_408)
                                                        value_409 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_403, value_408)
                                                        _stmt_stack[-1].append(value_409)
                                                        value_410 = _Cell(value_409)
                                                        _stmt_stack[-1].append(value_410)
                                                        value_411 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_398, value_399, value_410)
                                                    value_412 = local_t2p_l9242_00d4986395_380
                                                    value_413 = value_412
                                                return value_413
                                            value_414 = _roots.keep(value_379())
                                            value_415 = _Cell(value_414)
                                            _stmt_stack[-1].append(value_415)
                                            value_416 = _roots.keep(_Vector([value_378, value_415], 2))
                                            local_t2p_l9245_4820503085_416 = _roots.bind(_Cell(value_416))
                                        value_418 = _roots.keep(local_t2p_l9245_4820503085_416)
                                        value_419 = value_418
                                    value_420 = _Cell(value_419)
                                    _stmt_stack[-1].append(value_420)
                                    value_421 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_370, value_372, value_374, value_420)
                                    _stmt_stack[-1].append(value_421)
                                    value_422 = value_421
                        else:
                            pass
            _stmt_stack.append([])
            try:
                value_423 = local_t2p_l9219_030521e77e_31
                value_424 = _Cell(value_423)
                _stmt_stack[-1].append(value_424)
                value_425 = False
                value_426 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_425,))
                _stmt_stack[-1].append(value_426)
                value_427 = _Cell(value_426)
                _stmt_stack[-1].append(value_427)
                value_428 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_424, value_427)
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
                value_429 = _Cell("")
                _stmt_stack[-1].append(value_429)
                value_430 = _Cell(0.0)
                _stmt_stack[-1].append(value_430)
                value_431 = _Cell("()=>{if(disposed)return;disposed=true;dispose();this._factoryStores.delete(definition);if(definition.store!==void 0&&typeof definition.store!==`function`)this._release(definition.store)}")
                _stmt_stack[-1].append(value_431)
                value_432 = _Cell(False)
                _stmt_stack[-1].append(value_432)
                value_433 = _Cell(True)
                _stmt_stack[-1].append(value_433)
                value_434 = local_t2p_l9203_4d4bd5fe7e_0.get()
                _stmt_stack[-1].append(value_434)
                value_435 = _Cell(value_434)
                _stmt_stack[-1].append(value_435)
                value_436 = local_t2p_l9211_728e3372b1_8.get()
                _stmt_stack[-1].append(value_436)
                value_437 = _Cell(value_436)
                _stmt_stack[-1].append(value_437)
                value_438 = local_t2p_l9217_16caf90fe6_23
                value_439 = _Cell(value_438)
                _stmt_stack[-1].append(value_439)
                value_440 = local_t2p_l9218_89beddb69b_27
                value_441 = _Cell(value_440)
                _stmt_stack[-1].append(value_441)
                value_442 = local_t2p_l9219_030521e77e_31
                value_443 = _Cell(value_442)
                _stmt_stack[-1].append(value_443)
                def value_444(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5, argument6, argument7, argument8):
                        return unit_48257737a064.fn_resource_0_mjs_t2p_call_70334____df5c135600(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                    def clone():
                        value_445 = capture0.get()
                        value_446 = _Cell(value_445)
                        value_447 = capture1.get()
                        value_448 = _storage._copy_1aae260824799b(value_447, True)
                        value_449 = _Cell(value_448)
                        value_450 = capture2.get()
                        value_451 = _Cell(value_450)
                        value_452 = capture3.get()
                        value_453 = _Cell(value_452)
                        value_454 = capture4.get()
                        value_455 = _Cell(value_454)
                        return value_444(value_446, value_449, value_451, value_453, value_455)
                    return _Function(unit_48257737a064.fn_resource_0_mjs_t2p_call_70334____df5c135600, invoke, clone, state._function_code(unit_48257737a064.fn_resource_0_mjs_t2p_call_70334____df5c135600), (state, capture0, capture1, capture2, capture3, capture4,))
                value_456 = _roots.keep(value_444(value_435, value_437, value_439, value_441, value_443))
                value_457 = _Cell(value_456)
                _stmt_stack[-1].append(value_457)
                value_458 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_429, value_430, value_431, value_432, value_433, value_457)
                _stmt_stack[-1].append(value_458)
                raise _Return(value_458)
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
                value_459 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_459)
                raise _Return(value_459)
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

_linked_fn_resource_0_mjs_t2p_call_70614____28f9aef113 = False
def fn_resource_0_mjs_t2p_call_70614____28f9aef113(state, local_t2p_l9268_87139cf508_0, local_t2p_l9269_d60cc4b09b_1, local_t2p_l9270_987438aa1a_2, local_t2p_l9271_7090e38173_3, local_t2p_l9272_633e174f8c_4, local_t2p_l9273_2cef840899_5):
    "Generated function: fn_resource_0_mjs_t2p_call_70614____28f9aef113"
    global _linked_fn_resource_0_mjs_t2p_call_70614____28f9aef113, unit_2d3b924127bd, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_70614____28f9aef113:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_70614____28f9aef113 = True
    with state._heap.frame(state, (local_t2p_l9268_87139cf508_0, local_t2p_l9269_d60cc4b09b_1, local_t2p_l9270_987438aa1a_2, local_t2p_l9271_7090e38173_3, local_t2p_l9272_633e174f8c_4, local_t2p_l9273_2cef840899_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l9268_87139cf508_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l9269_d60cc4b09b_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l9273_2cef840899_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l9270_987438aa1a_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l9271_7090e38173_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l9273_2cef840899_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l9273_2cef840899_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_fn_70614____0c949a7148(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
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

_linked_fn_resource_0_mjs_t2p_call_70706____84ca8bdc0e = False
def fn_resource_0_mjs_t2p_call_70706____84ca8bdc0e(state, local_t2p_l9300_ed10f2a5f7_0, local_t2p_l9301_85341629fb_1, local_t2p_l9302_88fe43a65b_2, local_t2p_l9303_03f8baecda_3, local_t2p_l9304_83b8fea438_4, local_t2p_l9305_f8829de7e8_5):
    "Generated function: fn_resource_0_mjs_t2p_call_70706____84ca8bdc0e"
    global _linked_fn_resource_0_mjs_t2p_call_70706____84ca8bdc0e, unit_8bbb157562b1, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_call_70706____84ca8bdc0e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_call_70706____84ca8bdc0e = True
    with state._heap.frame(state, (local_t2p_l9300_ed10f2a5f7_0, local_t2p_l9301_85341629fb_1, local_t2p_l9302_88fe43a65b_2, local_t2p_l9303_03f8baecda_3, local_t2p_l9304_83b8fea438_4, local_t2p_l9305_f8829de7e8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l9300_ed10f2a5f7_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l9301_85341629fb_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l9305_f8829de7e8_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l9302_88fe43a65b_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l9303_03f8baecda_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l9305_f8829de7e8_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fbeb2080251a.fn_resource_0_mjs_t2p_fn_70706____a903da3d90(state, value_8, value_10, value_12, value_14, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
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

_linked_fn_resource_0_mjs_t2p_call_71393____465d70f202 = False
def fn_resource_0_mjs_t2p_call_71393____465d70f202(state, local_t2p_l9454_656fcbbe8d_0, local_t2p_l9455_c0366804c0_1, local_t2p_l9456_8b215d408c_2, local_t2p_l9457_f3ed07d2a3_3, local_t2p_l9458_61a6f83ac8_4, local_t2p_l9459_b8e381ecb3_5):
    "Generated function: fn_resource_0_mjs_t2p_call_71393____465d70f202"
    global _linked_fn_resource_0_mjs_t2p_call_71393____465d70f202, unit_8bbb157562b1, unit_e54da5a4103e
    if not _linked_fn_resource_0_mjs_t2p_call_71393____465d70f202:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        _linked_fn_resource_0_mjs_t2p_call_71393____465d70f202 = True
    with state._heap.frame(state, (local_t2p_l9454_656fcbbe8d_0, local_t2p_l9455_c0366804c0_1, local_t2p_l9456_8b215d408c_2, local_t2p_l9457_f3ed07d2a3_3, local_t2p_l9458_61a6f83ac8_4, local_t2p_l9459_b8e381ecb3_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l9454_656fcbbe8d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l9455_c0366804c0_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l9459_b8e381ecb3_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l9456_8b215d408c_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l9457_f3ed07d2a3_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l9459_b8e381ecb3_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l9459_b8e381ecb3_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_e54da5a4103e.fn_resource_0_mjs_t2p_fn_71393____3353523604(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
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

_linked_fn_resource_0_mjs_t2p_fn_74744____e37acc6ba9 = False
def fn_resource_0_mjs_t2p_fn_74744____e37acc6ba9(state, local_t2p_l9815_d0d9ffd0ac_0, local_t2p_l9816_a8b48cd50d_1, local_t2p_l9817_b0f1493fd9_2, local_t2p_l9818_6b23263a50_3, local_t2p_l9819_ee619ff95e_4, local_t2p_l9820_0b1b4f9b31_5, local_t2p_l9821_38939b8f45_6, local_t2p_l9822_0a37367580_7):
    "Generated function: fn_resource_0_mjs_t2p_fn_74744____e37acc6ba9"
    global _linked_fn_resource_0_mjs_t2p_fn_74744____e37acc6ba9, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_74744____e37acc6ba9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_74744____e37acc6ba9 = True
    with state._heap.frame(state, (local_t2p_l9815_d0d9ffd0ac_0, local_t2p_l9816_a8b48cd50d_1, local_t2p_l9817_b0f1493fd9_2, local_t2p_l9818_6b23263a50_3, local_t2p_l9819_ee619ff95e_4, local_t2p_l9820_0b1b4f9b31_5, local_t2p_l9821_38939b8f45_6, local_t2p_l9822_0a37367580_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l9819_ee619ff95e_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_12)
                if value_13:
                    try:
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _roots.operands[0].append(value_14)
                        return value_14
                    finally:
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
                    with _roots.heap.scope_context:
                        try:
                            value_15 = True
                            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_15,))
                            local_t2p_l9823_ee7e238a2b_16 = value_16
                            _roots.scopes[-1].append(local_t2p_l9823_ee7e238a2b_16)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_18 = local_t2p_l9819_ee619ff95e_4.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l9823_ee7e238a2b_16
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_19, value_21)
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
                        value_23 = local_t2p_l9823_ee7e238a2b_16
                        value_24 = value_23
                    value_25 = _roots.keep(value_24)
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
                        value_26 = local_t2p_l9818_6b23263a50_3.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l9824_dd6e7045ee_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l9824_dd6e7045ee_28)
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
                        value_30 = "retainers"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_30,))
                        local_t2p_l9825_c5e510cf1b_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l9825_c5e510cf1b_31)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_33 = local_t2p_l9824_dd6e7045ee_28
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l9825_c5e510cf1b_31
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_345123____7c542ff6c5(state, value_34, value_36)
                            _stmt_stack[-1].append(value_37)
                            local_t2p_l9826_488f00e1a3_37 = value_37
                            _roots.scopes[-1].append(local_t2p_l9826_488f00e1a3_37)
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
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_39 = local_t2p_l9826_488f00e1a3_37
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = 1.0
                                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_41,))
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSubtract_356315____6f70862c4f(state, value_40, value_43)
                                _stmt_stack[-1].append(value_44)
                                local_t2p_l9827_2e413aeb3d_44 = value_44
                                _roots.scopes[-1].append(local_t2p_l9827_2e413aeb3d_44)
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
                                value_46 = local_t2p_l9824_dd6e7045ee_28
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l9825_c5e510cf1b_31
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = local_t2p_l9827_2e413aeb3d_44
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell(True)
                                _stmt_stack[-1].append(value_52)
                                value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_47, value_49, value_51, value_52)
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
                            value_54 = local_t2p_l9827_2e413aeb3d_44
                            value_55 = value_54
                        value_56 = _roots.keep(value_55)
                    value_57 = _roots.keep(value_56)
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
                value_58 = local_t2p_l9818_6b23263a50_3.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell("retainers")
                _stmt_stack[-1].append(value_62)
                value_63 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_61, value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = 0.0
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_65,))
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_64, value_67)
                value_69 = not (value_68)
                value_70 = value_69
                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_70,))
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_72)
                if value_73:
                    try:
                        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _roots.operands[0].append(value_74)
                        return value_74
                    finally:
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
                    _stmt_stack.append([])
                    try:
                        value_75 = local_t2p_l9817_b0f1493fd9_2.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell("mounted")
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_78, value_79)
                        _stmt_stack[-1].append(value_80)
                        local_t2p_l9828_42b72d4aff_80 = value_80
                        _roots.scopes[-1].append(local_t2p_l9828_42b72d4aff_80)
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
                        value_82 = local_t2p_l9828_42b72d4aff_80
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = "delete"
                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_84,))
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_83, value_86)
                        _stmt_stack[-1].append(value_87)
                        local_t2p_l9829_bdd69b4d3d_87 = value_87
                        _roots.scopes[-1].append(local_t2p_l9829_bdd69b4d3d_87)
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
                        value_89 = local_t2p_l9828_42b72d4aff_80
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = local_t2p_l9829_bdd69b4d3d_87
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_90, value_92)
                        _stmt_stack[-1].append(value_93)
                        local_t2p_l9830_2e01977217_93 = value_93
                        _roots.scopes[-1].append(local_t2p_l9830_2e01977217_93)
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
                    value_95 = local_t2p_l9830_2e01977217_93
                    value_96 = _Cell(value_95)
                    _stmt_stack[-1].append(value_96)
                    value_97 = local_t2p_l9828_42b72d4aff_80
                    value_98 = _Cell(value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = local_t2p_l9829_bdd69b4d3d_87
                    value_100 = _Cell(value_99)
                    _stmt_stack[-1].append(value_100)
                    with _roots.heap.scope_context:
                        try:
                            value_101 = local_t2p_l9816_a8b48cd50d_1.get()
                            value_102 = _Cell(value_101)
                            value_103 = _Vector([value_102], 1)
                            local_t2p_l9831_3f59564b2c_103 = _roots.bind(_Cell(value_103))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_105 = _roots.keep(local_t2p_l9831_3f59564b2c_103)
                        value_106 = value_105
                    value_107 = _Cell(value_106)
                    _stmt_stack[-1].append(value_107)
                    value_108 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_96, value_98, value_100, value_107)
                    _stmt_stack[-1].append(value_108)
                    value_109 = value_108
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
                value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_110)
                return value_110
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_78210____58930faffe = False
def fn_resource_0_mjs_t2p_call_78210____58930faffe(state, local_t2p_l10175_1f3c8fd6c7_0, local_t2p_l10176_2a3800ef30_1, local_t2p_l10177_e02f53e33b_2, local_t2p_l10178_e724f2d659_3, local_t2p_l10179_5bd13156b2_4, local_t2p_l10180_4ce492e25c_5):
    "Generated function: fn_resource_0_mjs_t2p_call_78210____58930faffe"
    global _linked_fn_resource_0_mjs_t2p_call_78210____58930faffe, unit_8bbb157562b1, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_call_78210____58930faffe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_call_78210____58930faffe = True
    with state._heap.frame(state, (local_t2p_l10175_1f3c8fd6c7_0, local_t2p_l10176_2a3800ef30_1, local_t2p_l10177_e02f53e33b_2, local_t2p_l10178_e724f2d659_3, local_t2p_l10179_5bd13156b2_4, local_t2p_l10180_4ce492e25c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l10175_1f3c8fd6c7_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l10176_2a3800ef30_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l10180_4ce492e25c_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l10177_e02f53e33b_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l10178_e724f2d659_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l10180_4ce492e25c_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_fn_78210____63d3b6ef40(state, value_8, value_10, value_12, value_14, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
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

_linked_fn_resource_0_mjs_t2p_construct_78170____b8d0fff915 = False
def fn_resource_0_mjs_t2p_construct_78170____b8d0fff915(state, local_t2p_l10208_6b22410eb8_0, local_t2p_l10209_e4c8fc49cb_1, local_t2p_l10210_913fd72ae6_2, local_t2p_l10211_3991b5e6ab_3):
    "Generated function: fn_resource_0_mjs_t2p_construct_78170____b8d0fff915"
    global _linked_fn_resource_0_mjs_t2p_construct_78170____b8d0fff915, unit_36522bb3f655
    if not _linked_fn_resource_0_mjs_t2p_construct_78170____b8d0fff915:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        _linked_fn_resource_0_mjs_t2p_construct_78170____b8d0fff915 = True
    with state._heap.frame(state, (local_t2p_l10208_6b22410eb8_0, local_t2p_l10209_e4c8fc49cb_1, local_t2p_l10210_913fd72ae6_2, local_t2p_l10211_3991b5e6ab_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l10208_6b22410eb8_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l10209_e4c8fc49cb_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l10211_3991b5e6ab_3.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_36522bb3f655.fn_resource_0_mjs_t2p_ctor_78170____a48be57ed9(state, value_6, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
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

_linked_fn_resource_0_mjs_t2p_fn_81305____270bcb97cf = False
def fn_resource_0_mjs_t2p_fn_81305____270bcb97cf(state, local_t2p_l10307_beb7d74b20_0, local_t2p_l10308_536db9b243_1, local_t2p_l10309_9fde724776_2, local_t2p_l10310_0aecc101fe_3, local_t2p_l10311_15174a0c83_4, local_t2p_l10312_6fa9649048_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_81305____270bcb97cf"
    global _linked_fn_resource_0_mjs_t2p_fn_81305____270bcb97cf, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_81305____270bcb97cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_81305____270bcb97cf = True
    with state._heap.frame(state, (local_t2p_l10307_beb7d74b20_0, local_t2p_l10308_536db9b243_1, local_t2p_l10309_9fde724776_2, local_t2p_l10310_0aecc101fe_3, local_t2p_l10311_15174a0c83_4, local_t2p_l10312_6fa9649048_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l10308_536db9b243_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("modules")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l10313_4467832a38_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l10313_4467832a38_10)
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
                        value_12 = local_t2p_l10313_4467832a38_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "resolveAsset"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l10314_52d66a6acb_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l10314_52d66a6acb_17)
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
                        value_19 = local_t2p_l10313_4467832a38_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l10314_52d66a6acb_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l10315_23e31edc4b_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l10315_23e31edc4b_23)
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
                    value_25 = local_t2p_l10315_23e31edc4b_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l10313_4467832a38_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l10314_52d66a6acb_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l10312_6fa9649048_5.get()
                            value_32 = _Cell(value_31)
                            value_33 = _Vector([value_32], 1)
                            local_t2p_l10316_e014a62ff8_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l10316_e014a62ff8_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_26, value_28, value_30, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
                _roots.operands[0].append(value_39)
                return value_39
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

_linked_fn_resource_0_mjs_t2p_call_81305____e13add5b83 = False
def fn_resource_0_mjs_t2p_call_81305____e13add5b83(state, local_t2p_l10317_ee14dadcb5_0, local_t2p_l10318_a40cc606d6_1, local_t2p_l10319_d8aa1b2c93_2, local_t2p_l10320_723a821aff_3, local_t2p_l10321_34d233b779_4, local_t2p_l10322_c5470bf3cb_5):
    "Generated function: fn_resource_0_mjs_t2p_call_81305____e13add5b83"
    global _linked_fn_resource_0_mjs_t2p_call_81305____e13add5b83, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_81305____e13add5b83:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_81305____e13add5b83 = True
    with state._heap.frame(state, (local_t2p_l10317_ee14dadcb5_0, local_t2p_l10318_a40cc606d6_1, local_t2p_l10319_d8aa1b2c93_2, local_t2p_l10320_723a821aff_3, local_t2p_l10321_34d233b779_4, local_t2p_l10322_c5470bf3cb_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l10317_ee14dadcb5_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l10318_a40cc606d6_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l10322_c5470bf3cb_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l10319_d8aa1b2c93_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l10320_723a821aff_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l10322_c5470bf3cb_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_resource_0_mjs_t2p_fn_81305____270bcb97cf(state, value_8, value_10, value_12, value_14, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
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

_linked_fn_resource_0_mjs_t2p_call_86211____fe6b68c464 = False
def fn_resource_0_mjs_t2p_call_86211____fe6b68c464(state, local_t2p_l10898_ce731c9f32_0, local_t2p_l10899_7d35f98965_1, local_t2p_l10900_b9635a1abe_2, local_t2p_l10901_2b13803d57_3, local_t2p_l10902_b17dac42ef_4, local_t2p_l10903_d6574960b8_5, local_t2p_l10904_26407622bd_6):
    "Generated function: fn_resource_0_mjs_t2p_call_86211____fe6b68c464"
    global _linked_fn_resource_0_mjs_t2p_call_86211____fe6b68c464, unit_48257737a064
    if not _linked_fn_resource_0_mjs_t2p_call_86211____fe6b68c464:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        _linked_fn_resource_0_mjs_t2p_call_86211____fe6b68c464 = True
    with state._heap.frame(state, (local_t2p_l10898_ce731c9f32_0, local_t2p_l10899_7d35f98965_1, local_t2p_l10900_b9635a1abe_2, local_t2p_l10901_2b13803d57_3, local_t2p_l10902_b17dac42ef_4, local_t2p_l10903_d6574960b8_5, local_t2p_l10904_26407622bd_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l10898_ce731c9f32_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l10899_7d35f98965_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l10900_b9635a1abe_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l10904_26407622bd_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l10901_2b13803d57_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l10902_b17dac42ef_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_48257737a064.fn_resource_0_mjs_t2p_fn_86211____559960f522(state, value_9, value_11, value_13, value_15, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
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

_linked_fn_resource_0_mjs_t2p_call_86344____c8404b85ce = False
def fn_resource_0_mjs_t2p_call_86344____c8404b85ce(state, local_t2p_l11051_20fda4b4b6_0, local_t2p_l11052_84227bc009_1, local_t2p_l11053_c863253c3e_2, local_t2p_l11054_cbeb9b5e04_3, local_t2p_l11055_028d6148da_4, local_t2p_l11056_5d887167d1_5, local_t2p_l11057_09b916db5f_6, local_t2p_l11058_d4c39e5c37_7, local_t2p_l11059_4a60037f81_8):
    "Generated function: fn_resource_0_mjs_t2p_call_86344____c8404b85ce"
    global _linked_fn_resource_0_mjs_t2p_call_86344____c8404b85ce, unit_8bbb157562b1, unit_ad0ba3e4a0c1
    if not _linked_fn_resource_0_mjs_t2p_call_86344____c8404b85ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        _linked_fn_resource_0_mjs_t2p_call_86344____c8404b85ce = True
    with state._heap.frame(state, (local_t2p_l11051_20fda4b4b6_0, local_t2p_l11052_84227bc009_1, local_t2p_l11053_c863253c3e_2, local_t2p_l11054_cbeb9b5e04_3, local_t2p_l11055_028d6148da_4, local_t2p_l11056_5d887167d1_5, local_t2p_l11057_09b916db5f_6, local_t2p_l11058_d4c39e5c37_7, local_t2p_l11059_4a60037f81_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l11051_20fda4b4b6_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l11052_84227bc009_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l11053_c863253c3e_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l11054_cbeb9b5e04_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l11055_028d6148da_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l11056_5d887167d1_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l11057_09b916db5f_6.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l11058_d4c39e5c37_7.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l11059_4a60037f81_8.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(0.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_method_86344____a30a866e14(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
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

_linked_fn_resource_0_mjs_t2p_class_expression_8520_59548e6775 = False
def fn_resource_0_mjs_t2p_class_expression_8520_59548e6775(state, local_t2p_l11083_cc0b753c61_0, local_t2p_l11084_3f233e93fe_1, local_t2p_l11085_9a77cf42d7_2, local_t2p_l11086_b91753d4ae_3, local_t2p_l11087_1b9ee65861_4, local_t2p_l11088_b0ef432f45_5):
    "Generated function: fn_resource_0_mjs_t2p_class_expression_8520_59548e6775"
    global _linked_fn_resource_0_mjs_t2p_class_expression_8520_59548e6775, unit_0f7ae018257e, unit_232313f05355, unit_3d0c4d3b503e, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e54da5a4103e, unit_e8a5ae1c6959, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_class_expression_8520_59548e6775:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_class_expression_8520_59548e6775 = True
    with state._heap.frame(state, (local_t2p_l11083_cc0b753c61_0, local_t2p_l11084_3f233e93fe_1, local_t2p_l11085_9a77cf42d7_2, local_t2p_l11086_b91753d4ae_3, local_t2p_l11087_1b9ee65861_4, local_t2p_l11088_b0ef432f45_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("UiRenderer")
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(False)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l11089_c120bb55a6_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l11089_c120bb55a6_9)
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
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        local_t2p_l11090_ecf1779b1c_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l11090_ecf1779b1c_11)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = _Cell("UiRenderer")
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l11089_c120bb55a6_9
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l11083_cc0b753c61_0.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l11084_3f233e93fe_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l11085_9a77cf42d7_2.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l11086_b91753d4ae_3.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l11087_1b9ee65861_4.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l11088_b0ef432f45_5.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        def value_28(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                            def invoke(argument7, argument8, argument9):
                                return unit_e54da5a4103e.fn_resource_0_mjs_t2p_construct_85202____65edbf2c3b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7), _Cell(argument8), _Cell(argument9))
                            def clone():
                                value_29 = capture0.get()
                                value_30 = _Cell(value_29)
                                value_31 = capture1.get()
                                value_32 = _Cell(value_31)
                                value_33 = capture2.get()
                                value_34 = _Cell(value_33)
                                value_35 = capture3.get()
                                value_36 = _Cell(value_35)
                                value_37 = capture4.get()
                                value_38 = _Cell(value_37)
                                value_39 = capture5.get()
                                value_40 = _Cell(value_39)
                                value_41 = capture6.get()
                                value_42 = _Cell(value_41)
                                return value_28(value_30, value_32, value_34, value_36, value_38, value_40, value_42)
                            return _Function(unit_e54da5a4103e.fn_resource_0_mjs_t2p_construct_85202____65edbf2c3b, invoke, clone, state._function_code(unit_e54da5a4103e.fn_resource_0_mjs_t2p_construct_85202____65edbf2c3b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                        value_43 = _roots.keep(value_28(value_15, value_17, value_19, value_21, value_23, value_25, value_27))
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l11090_ecf1779b1c_11
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_232313f05355.fn_t2p_rt_core_ts_jsSourceClassNew_84369____8865bd7be9(state, value_13, value_44, value_46)
                        _stmt_stack[-1].append(value_47)
                        local_t2p_l11091_a317524c89_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l11091_a317524c89_47)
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
                        value_49 = local_t2p_l11091_a317524c89_47
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell("prototype")
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_50, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l11092_f743e1d3e2_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l11092_f743e1d3e2_52)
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
                        value_54 = local_t2p_l11092_f743e1d3e2_52
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell("mount")
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell("mount")
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(1.0)
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l11089_c120bb55a6_9
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = local_t2p_l11083_cc0b753c61_0.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = local_t2p_l11084_3f233e93fe_1.get()
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l11085_9a77cf42d7_2.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = local_t2p_l11086_b91753d4ae_3.get()
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = local_t2p_l11087_1b9ee65861_4.get()
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = local_t2p_l11088_b0ef432f45_5.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        def value_73(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                            def invoke(argument7, argument8):
                                return unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_85265____e53182ad09(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7), _Cell(argument8))
                            def clone():
                                value_74 = capture0.get()
                                value_75 = _Cell(value_74)
                                value_76 = capture1.get()
                                value_77 = _Cell(value_76)
                                value_78 = capture2.get()
                                value_79 = _Cell(value_78)
                                value_80 = capture3.get()
                                value_81 = _Cell(value_80)
                                value_82 = capture4.get()
                                value_83 = _Cell(value_82)
                                value_84 = capture5.get()
                                value_85 = _Cell(value_84)
                                value_86 = capture6.get()
                                value_87 = _Cell(value_86)
                                return value_73(value_75, value_77, value_79, value_81, value_83, value_85, value_87)
                            return _Function(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_85265____e53182ad09, invoke, clone, state._function_code(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_85265____e53182ad09), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                        value_88 = _roots.keep(value_73(value_60, value_62, value_64, value_66, value_68, value_70, value_72))
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_57, value_58, value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_55, value_56, value_91)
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
                        value_93 = local_t2p_l11092_f743e1d3e2_52
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell("dispose")
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell("dispose")
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(0.0)
                        _stmt_stack[-1].append(value_97)
                        value_98 = local_t2p_l11089_c120bb55a6_9
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l11083_cc0b753c61_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l11084_3f233e93fe_1.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l11085_9a77cf42d7_2.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l11086_b91753d4ae_3.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l11087_1b9ee65861_4.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l11088_b0ef432f45_5.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        def value_112(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                            def invoke(argument7, argument8):
                                return unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_86239____9eee754247(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7), _Cell(argument8))
                            def clone():
                                value_113 = capture0.get()
                                value_114 = _Cell(value_113)
                                value_115 = capture1.get()
                                value_116 = _Cell(value_115)
                                value_117 = capture2.get()
                                value_118 = _Cell(value_117)
                                value_119 = capture3.get()
                                value_120 = _Cell(value_119)
                                value_121 = capture4.get()
                                value_122 = _Cell(value_121)
                                value_123 = capture5.get()
                                value_124 = _Cell(value_123)
                                value_125 = capture6.get()
                                value_126 = _Cell(value_125)
                                return value_112(value_114, value_116, value_118, value_120, value_122, value_124, value_126)
                            return _Function(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_86239____9eee754247, invoke, clone, state._function_code(unit_0f7ae018257e.fn_resource_0_mjs_t2p_call_86239____9eee754247), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                        value_127 = _roots.keep(value_112(value_99, value_101, value_103, value_105, value_107, value_109, value_111))
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_96, value_97, value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_94, value_95, value_130)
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
                        value_132 = local_t2p_l11092_f743e1d3e2_52
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell("unmount")
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell("unmount")
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell(1.0)
                        _stmt_stack[-1].append(value_136)
                        value_137 = local_t2p_l11089_c120bb55a6_9
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = local_t2p_l11083_cc0b753c61_0.get()
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = local_t2p_l11084_3f233e93fe_1.get()
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = local_t2p_l11085_9a77cf42d7_2.get()
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = local_t2p_l11086_b91753d4ae_3.get()
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = local_t2p_l11087_1b9ee65861_4.get()
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = local_t2p_l11088_b0ef432f45_5.get()
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        def value_151(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                            def invoke(argument7, argument8):
                                return fn_resource_0_mjs_t2p_call_86344____c8404b85ce(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7), _Cell(argument8))
                            def clone():
                                value_152 = capture0.get()
                                value_153 = _Cell(value_152)
                                value_154 = capture1.get()
                                value_155 = _Cell(value_154)
                                value_156 = capture2.get()
                                value_157 = _Cell(value_156)
                                value_158 = capture3.get()
                                value_159 = _Cell(value_158)
                                value_160 = capture4.get()
                                value_161 = _Cell(value_160)
                                value_162 = capture5.get()
                                value_163 = _Cell(value_162)
                                value_164 = capture6.get()
                                value_165 = _Cell(value_164)
                                return value_151(value_153, value_155, value_157, value_159, value_161, value_163, value_165)
                            return _Function(fn_resource_0_mjs_t2p_call_86344____c8404b85ce, invoke, clone, state._function_code(fn_resource_0_mjs_t2p_call_86344____c8404b85ce), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                        value_166 = _roots.keep(value_151(value_138, value_140, value_142, value_144, value_146, value_148, value_150))
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_135, value_136, value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = _Cell(value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_133, value_134, value_169)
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
                        value_171 = local_t2p_l11089_c120bb55a6_9
                        value_172 = _Cell(value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = local_t2p_l11091_a317524c89_47
                        value_174 = _Cell(value_173)
                        _stmt_stack[-1].append(value_174)
                        value_175 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_172, value_174)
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
                    value_176 = local_t2p_l11091_a317524c89_47
                    value_177 = value_176
                _roots.operands[0].append(value_177)
                return value_177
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
