# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_def3262dc4 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_def3262dc4(state, local_t2p_l37099_f059a2c796_0, local_t2p_l37100_fb82d40e17_1, local_t2p_l37101_01b1c28df7_2) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_def3262dc4"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_def3262dc4, unit_966180b1a7d2, unit_a28d0c353178, unit_a3f5c78ce292, unit_e775cce15a84
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_def3262dc4:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_6 as unit_966180b1a7d2
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_e as unit_e775cce15a84
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_def3262dc4 = True
    with state._heap.frame(state, (local_t2p_l37099_f059a2c796_0, local_t2p_l37100_fb82d40e17_1, local_t2p_l37101_01b1c28df7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l37101_01b1c28df7_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_7)
                if value_8:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l37101_01b1c28df7_2.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l37099_f059a2c796_0.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _storage._copy_722c8d56560652(value_11, False)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l37100_fb82d40e17_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        def value_16(capture0, capture1):
                            def invoke(argument2):
                                return unit_e775cce15a84.fn_t2p_main__desktop_bindings_window_ts_t2p_027fd6c3dd(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_17 = capture0.get()
                                value_18 = _storage._copy_722c8d56560652(value_17, True)
                                value_19 = _Cell(value_18)
                                value_20 = capture1.get()
                                value_21 = _Cell(value_20)
                                return value_16(value_19, value_21)
                            return _Function(unit_e775cce15a84.fn_t2p_main__desktop_bindings_window_ts_t2p_027fd6c3dd, invoke, clone, state._function_code(unit_e775cce15a84.fn_t2p_main__desktop_bindings_window_ts_t2p_027fd6c3dd), (state, capture0, capture1,))
                        value_22 = _roots.keep(value_16(value_13, value_15))
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_23)
                    except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l37101_01b1c28df7_2.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l37099_f059a2c796_0.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _storage._copy_722c8d56560652(value_27, False)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l37100_fb82d40e17_1.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        def value_32(capture0, capture1):
                            def invoke(argument2):
                                return unit_966180b1a7d2.fn_t2p_main__desktop_bindings_window_ts_t2p_d23bb18dd5(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_33 = capture0.get()
                                value_34 = _storage._copy_722c8d56560652(value_33, True)
                                value_35 = _Cell(value_34)
                                value_36 = capture1.get()
                                value_37 = _Cell(value_36)
                                return value_32(value_35, value_37)
                            return _Function(unit_966180b1a7d2.fn_t2p_main__desktop_bindings_window_ts_t2p_d23bb18dd5, invoke, clone, state._function_code(unit_966180b1a7d2.fn_t2p_main__desktop_bindings_window_ts_t2p_d23bb18dd5), (state, capture0, capture1,))
                        value_38 = _roots.keep(value_32(value_29, value_31))
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_66d84433e3 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_66d84433e3(state, local_t2p_l37102_e4d4aa4556_0, local_t2p_l37103_04e8d5d9fe_1, local_t2p_l37104_e4e05e5764_2) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_66d84433e3"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_66d84433e3, unit_a28d0c353178
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_66d84433e3:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_66d84433e3 = True
    with state._heap.frame(state, (local_t2p_l37102_e4d4aa4556_0, local_t2p_l37103_04e8d5d9fe_1, local_t2p_l37104_e4e05e5764_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l37104_e4e05e5764_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l37103_04e8d5d9fe_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l37104_e4e05e5764_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l37102_e4d4aa4556_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l37103_04e8d5d9fe_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return fn_t2p_main__desktop_bindings_window_ts_t2p_def3262dc4(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _storage._copy_722c8d56560652(value_19, True)
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _Cell(value_22)
                        return value_18(value_21, value_23)
                    return _Function(fn_t2p_main__desktop_bindings_window_ts_t2p_def3262dc4, invoke, clone, state._function_code(fn_t2p_main__desktop_bindings_window_ts_t2p_def3262dc4), (state, capture0, capture1,))
                value_24 = _roots.keep(value_18(value_15, value_17))
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_25)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_91c3cb96a7 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_91c3cb96a7(state, local_t2p_l37108_f19de09045_0, local_t2p_l37109_5c98ab0b22_1, local_t2p_l37110_8a6c646095_2) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_91c3cb96a7"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_91c3cb96a7, unit_a28d0c353178, unit_a3874a32cfb8, unit_cddd78860b9d
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_91c3cb96a7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_c as unit_a3874a32cfb8
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_d as unit_cddd78860b9d
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_91c3cb96a7 = True
    with state._heap.frame(state, (local_t2p_l37108_f19de09045_0, local_t2p_l37109_5c98ab0b22_1, local_t2p_l37110_8a6c646095_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l37110_8a6c646095_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l37108_f19de09045_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _storage._copy_722c8d56560652(value_6, False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l37109_5c98ab0b22_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11(capture0, capture1):
                    def invoke(argument2):
                        return unit_cddd78860b9d.fn_t2p_main__desktop_bindings_window_ts_t2p_b95712830e(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _storage._copy_722c8d56560652(value_12, True)
                        value_14 = _Cell(value_13)
                        value_15 = capture1.get()
                        value_16 = _Cell(value_15)
                        return value_11(value_14, value_16)
                    return _Function(unit_cddd78860b9d.fn_t2p_main__desktop_bindings_window_ts_t2p_b95712830e, invoke, clone, state._function_code(unit_cddd78860b9d.fn_t2p_main__desktop_bindings_window_ts_t2p_b95712830e), (state, capture0, capture1,))
                value_17 = _roots.keep(value_11(value_8, value_10))
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e(state, value_5, value_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l37110_8a6c646095_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l37108_f19de09045_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l37109_5c98ab0b22_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                def value_27(capture0, capture1):
                    def invoke(argument2):
                        return unit_a3874a32cfb8.fn_t2p_main__desktop_bindings_window_ts_t2p_355900d0d9(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _storage._copy_722c8d56560652(value_28, True)
                        value_30 = _Cell(value_29)
                        value_31 = capture1.get()
                        value_32 = _Cell(value_31)
                        return value_27(value_30, value_32)
                    return _Function(unit_a3874a32cfb8.fn_t2p_main__desktop_bindings_window_ts_t2p_355900d0d9, invoke, clone, state._function_code(unit_a3874a32cfb8.fn_t2p_main__desktop_bindings_window_ts_t2p_355900d0d9), (state, capture0, capture1,))
                value_33 = _roots.keep(value_27(value_24, value_26))
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_21, value_34)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_6ed5ede211 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_6ed5ede211(state, local_t2p_l37218_3d8f5a57b7_0, local_t2p_l37219_a40c86cddb_1) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_6ed5ede211"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_6ed5ede211, unit_a28d0c353178
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_6ed5ede211:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_6ed5ede211 = True
    with state._heap.frame(state, (local_t2p_l37218_3d8f5a57b7_0, local_t2p_l37219_a40c86cddb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l37219_a40c86cddb_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l37219_a40c86cddb_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_4, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_69bd465647 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_69bd465647(state, local_t2p_l37304_e5f81e21cd_0, local_t2p_l37305_89f0c19b01_1, local_t2p_l37306_ad05b663ec_2, local_t2p_l37307_59e515afd6_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_69bd465647"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_69bd465647, unit_a28d0c353178, unit_cddd78860b9d
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_69bd465647:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_d as unit_cddd78860b9d
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_69bd465647 = True
    with state._heap.frame(state, (local_t2p_l37304_e5f81e21cd_0, local_t2p_l37305_89f0c19b01_1, local_t2p_l37306_ad05b663ec_2, local_t2p_l37307_59e515afd6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37307_59e515afd6_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("state_1485")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("state")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_6, value_7, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l37307_59e515afd6_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l37304_e5f81e21cd_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l37305_89f0c19b01_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l37306_ad05b663ec_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                def value_22(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_cddd78860b9d.fn_t2p_main__desktop_bindings_window_ts_t2p_fd60e0f6a3(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_23 = capture0.get()
                        value_24 = _storage._copy_722c8d56560652(value_23, True)
                        value_25 = _Cell(value_24)
                        value_26 = capture1.get()
                        value_27 = _storage._copy_722c8d56560652(value_26, True)
                        value_28 = _Cell(value_27)
                        value_29 = capture2.get()
                        value_30 = _storage._copy_722c8d56560652(value_29, True)
                        value_31 = _Cell(value_30)
                        return value_22(value_25, value_28, value_31)
                    return _Function(unit_cddd78860b9d.fn_t2p_main__desktop_bindings_window_ts_t2p_fd60e0f6a3, invoke, clone, state._function_code(unit_cddd78860b9d.fn_t2p_main__desktop_bindings_window_ts_t2p_fd60e0f6a3), (state, capture0, capture1, capture2,))
                value_32 = _roots.keep(value_22(value_15, value_18, value_21))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_33)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_cc73d13b67 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_cc73d13b67(state, local_t2p_l37390_5d6a5cf0ed_0, local_t2p_l37391_b56ac2c879_1, local_t2p_l37392_dff256f281_2, local_t2p_l37393_46d7a4157b_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_cc73d13b67"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_cc73d13b67, unit_2e76a4fa00f0, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_e99ee3ce0b9d
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_cc73d13b67:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_3 as unit_2e76a4fa00f0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_electron.runtime.units.runtime_source import electron_main_globals_fbd14a3b50 as unit_e99ee3ce0b9d
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_cc73d13b67 = True
    with state._heap.frame(state, (local_t2p_l37390_5d6a5cf0ed_0, local_t2p_l37391_b56ac2c879_1, local_t2p_l37392_dff256f281_2, local_t2p_l37393_46d7a4157b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37393_46d7a4157b_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l37391_b56ac2c879_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _storage._copy_722c8d56560652(value_7, False)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("host")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("undefined")
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(True)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_e99ee3ce0b9d.fn_t2p_rt_electron_main_globals_ts_jsElectr_cd6b28a843(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_12, value_16)
                        value_18 = value_17
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l37394_92cf96d354_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l37394_92cf96d354_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l37394_92cf96d354_19
                    value_22 = _storage._copy_722c8d56560652(value_21, False)
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23)
                    if value_24:
                        value_26 = local_t2p_l37394_92cf96d354_19
                        value_27 = _storage._copy_722c8d56560652(value_26, False)
                        _stmt_stack[-1].append(value_27)
                        value_25 = value_27
                    else:
                        value_28 = local_t2p_l37390_5d6a5cf0ed_0.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _storage._copy_722c8d56560652(value_28, False)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("undefined")
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(True)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_e99ee3ce0b9d.fn_t2p_rt_electron_main_globals_ts_jsElectr_cd6b28a843(state, value_31, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_30, value_34)
                        value_36 = value_35
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
                        _stmt_stack[-1].append(value_37)
                        value_25 = value_37
                    value_38 = _roots.keep(value_25)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_39)
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = local_t2p_l37393_46d7a4157b_3.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l37390_5d6a5cf0ed_0.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _storage._copy_722c8d56560652(value_43, False)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l37391_b56ac2c879_1.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _storage._copy_722c8d56560652(value_46, False)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l37392_dff256f281_2.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _storage._copy_722c8d56560652(value_49, False)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                def value_52(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_2e76a4fa00f0.fn_t2p_main__desktop_bindings_window_ts_t2p_cd03ce816a(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_53 = capture0.get()
                        value_54 = _storage._copy_722c8d56560652(value_53, True)
                        value_55 = _Cell(value_54)
                        value_56 = capture1.get()
                        value_57 = _storage._copy_722c8d56560652(value_56, True)
                        value_58 = _Cell(value_57)
                        value_59 = capture2.get()
                        value_60 = _storage._copy_722c8d56560652(value_59, True)
                        value_61 = _Cell(value_60)
                        return value_52(value_55, value_58, value_61)
                    return _Function(unit_2e76a4fa00f0.fn_t2p_main__desktop_bindings_window_ts_t2p_cd03ce816a, invoke, clone, state._function_code(unit_2e76a4fa00f0.fn_t2p_main__desktop_bindings_window_ts_t2p_cd03ce816a), (state, capture0, capture1, capture2,))
                value_62 = _roots.keep(value_52(value_45, value_48, value_51))
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_42, value_63)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_6f5939d3d2 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_6f5939d3d2(state):
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_6f5939d3d2"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_6f5939d3d2, unit_73e301235121, unit_966180b1a7d2
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_6f5939d3d2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_6 as unit_966180b1a7d2
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_6f5939d3d2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("t2p_main__desktop_bindings_window_ts:16")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("originalWindowOperations")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(8.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_966180b1a7d2.fn_t2p_main__desktop_bindings_window_ts_t2p_d22df15566(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_966180b1a7d2.fn_t2p_main__desktop_bindings_window_ts_t2p_d22df15566, invoke, clone, state._function_code(unit_966180b1a7d2.fn_t2p_main__desktop_bindings_window_ts_t2p_d22df15566), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_223635d282 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_223635d282(state):
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_223635d282"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_223635d282, unit_253d8bd39d4a
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_223635d282:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_1 as unit_253d8bd39d4a
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_223635d282 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_253d8bd39d4a.fn_t2p_main__desktop_bindings_window_ts_t2p_38d9c19cee(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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
