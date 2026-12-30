# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_ebac6bf575 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_ebac6bf575(state, local_t2p_l37073_2385f0f9fe_0, local_t2p_l37074_4a61ee14a0_1, local_t2p_l37075_1e329085af_2) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_ebac6bf575"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_ebac6bf575, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_ebac6bf575:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_ebac6bf575 = True
    with state._heap.frame(state, (local_t2p_l37073_2385f0f9fe_0, local_t2p_l37074_4a61ee14a0_1, local_t2p_l37075_1e329085af_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l37075_1e329085af_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_5, value_7)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_6d66ea5f35 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_6d66ea5f35(state, local_t2p_l37088_6169d563a1_0, local_t2p_l37089_10a5105c04_1, local_t2p_l37090_17c2d894e8_2) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_6d66ea5f35"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_6d66ea5f35, unit_966180b1a7d2, unit_a28d0c353178
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_6d66ea5f35:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_6 as unit_966180b1a7d2
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_6d66ea5f35 = True
    with state._heap.frame(state, (local_t2p_l37088_6169d563a1_0, local_t2p_l37089_10a5105c04_1, local_t2p_l37090_17c2d894e8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l37090_17c2d894e8_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l37090_17c2d894e8_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l37088_6169d563a1_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l37089_10a5105c04_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0, capture1):
                    def invoke(argument2):
                        return unit_966180b1a7d2.fn_t2p_main__desktop_bindings_window_ts_t2p_d23bb18dd5(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _storage._copy_722c8d56560652(value_16, True)
                        value_18 = _Cell(value_17)
                        value_19 = capture1.get()
                        value_20 = _Cell(value_19)
                        return value_15(value_18, value_20)
                    return _Function(unit_966180b1a7d2.fn_t2p_main__desktop_bindings_window_ts_t2p_d23bb18dd5, invoke, clone, state._function_code(unit_966180b1a7d2.fn_t2p_main__desktop_bindings_window_ts_t2p_d23bb18dd5), (state, capture0, capture1,))
                value_21 = _roots.keep(value_15(value_12, value_14))
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_5, value_9, value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_12dc44ed9a = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_12dc44ed9a(state, local_t2p_l37166_571ae53005_0, local_t2p_l37167_e1f841887d_1, local_t2p_l37168_4acc762023_2, local_t2p_l37169_2e5c36495c_3, local_t2p_l37170_8d2bc87c02_4):
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_12dc44ed9a"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_12dc44ed9a, unit_c50c74c6b8ce
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_12dc44ed9a:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_7 as unit_c50c74c6b8ce
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_12dc44ed9a = True
    with state._heap.frame(state, (local_t2p_l37166_571ae53005_0, local_t2p_l37167_e1f841887d_1, local_t2p_l37168_4acc762023_2, local_t2p_l37169_2e5c36495c_3, local_t2p_l37170_8d2bc87c02_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l37166_571ae53005_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l37170_8d2bc87c02_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l37167_e1f841887d_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l37168_4acc762023_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c50c74c6b8ce.fn_t2p_main__desktop_bindings_window_ts_t2p_312caf3661(state, value_7, value_9, value_12, value_15)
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_cdf767d233 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_cdf767d233(state, local_t2p_l37171_32c663d159_0, local_t2p_l37172_fc1e75c52f_1, local_t2p_l37173_495b24f591_2, local_t2p_l37174_aac6953df2_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_cdf767d233"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_cdf767d233, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_cdf767d233:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_cdf767d233 = True
    with state._heap.frame(state, (local_t2p_l37171_32c663d159_0, local_t2p_l37172_fc1e75c52f_1, local_t2p_l37173_495b24f591_2, local_t2p_l37174_aac6953df2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37174_aac6953df2_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_6, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_d7ebafcef6 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_d7ebafcef6(state, local_t2p_l37179_48ec60514d_0, local_t2p_l37180_4b2d1f3584_1, local_t2p_l37181_5386c169e6_2, local_t2p_l37182_6ba436ccf1_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_d7ebafcef6"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_d7ebafcef6, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c50c74c6b8ce, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_d7ebafcef6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_7 as unit_c50c74c6b8ce
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_d7ebafcef6 = True
    with state._heap.frame(state, (local_t2p_l37179_48ec60514d_0, local_t2p_l37180_4b2d1f3584_1, local_t2p_l37181_5386c169e6_2, local_t2p_l37182_6ba436ccf1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37182_6ba436ccf1_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l37179_48ec60514d_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _storage._copy_722c8d56560652(value_7, False)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("account")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l37183_cc8d0790ea_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l37183_cc8d0790ea_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_13 = local_t2p_l37183_cc8d0790ea_11
                        value_14 = _storage._copy_722c8d56560652(value_13, False)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "start"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l37184_de15ecb4d8_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l37184_de15ecb4d8_19)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_21 = local_t2p_l37183_cc8d0790ea_11
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l37184_de15ecb4d8_19
                        value_25 = _storage._copy_722c8d56560652(value_24, False)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_23, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l37185_e3dc9dd9c7_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l37185_e3dc9dd9c7_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = local_t2p_l37185_e3dc9dd9c7_27
                    value_30 = _storage._copy_722c8d56560652(value_29, False)
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l37183_cc8d0790ea_11
                    value_33 = _storage._copy_722c8d56560652(value_32, False)
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l37184_de15ecb4d8_19
                    value_36 = _storage._copy_722c8d56560652(value_35, False)
                    _stmt_stack[-1].append(value_36)
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_38 = local_t2p_l37180_4b2d1f3584_1.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = _storage._copy_722c8d56560652(value_38, False)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l37181_5386c169e6_2.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _storage._copy_722c8d56560652(value_43, False)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell("id")
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_45, value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _roots.keep(_Vector([value_48], 1))
                                    local_t2p_l37186_a075424e25_49 = _roots.bind(_Cell(value_49))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_51 = _roots.keep(local_t2p_l37186_a075424e25_49)
                                value_52 = value_51
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell("desktopClientMetadata")
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(True)
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_40, value_42, value_53, value_54, value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _roots.keep(_Vector([value_57], 1))
                            local_t2p_l37187_5838f575a9_58 = _roots.bind(_Cell(value_58))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_60 = _roots.keep(local_t2p_l37187_5838f575a9_58)
                        value_61 = value_60
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_34, value_37, value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = value_63
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_65)
            except (_Return, _Thrown) as _stmt_error:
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
                value_67 = local_t2p_l37182_6ba436ccf1_3.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l37179_48ec60514d_0.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _storage._copy_722c8d56560652(value_69, False)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l37180_4b2d1f3584_1.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _storage._copy_722c8d56560652(value_72, False)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l37181_5386c169e6_2.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _storage._copy_722c8d56560652(value_75, False)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                def value_78(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_c50c74c6b8ce.fn_t2p_main__desktop_bindings_window_ts_t2p_603a258020(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_79 = capture0.get()
                        value_80 = _storage._copy_722c8d56560652(value_79, True)
                        value_81 = _Cell(value_80)
                        value_82 = capture1.get()
                        value_83 = _storage._copy_722c8d56560652(value_82, True)
                        value_84 = _Cell(value_83)
                        value_85 = capture2.get()
                        value_86 = _storage._copy_722c8d56560652(value_85, True)
                        value_87 = _Cell(value_86)
                        return value_78(value_81, value_84, value_87)
                    return _Function(unit_c50c74c6b8ce.fn_t2p_main__desktop_bindings_window_ts_t2p_603a258020, invoke, clone, state._function_code(unit_c50c74c6b8ce.fn_t2p_main__desktop_bindings_window_ts_t2p_603a258020), (state, capture0, capture1, capture2,))
                value_88 = _roots.keep(value_78(value_71, value_74, value_77))
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_68, value_89)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_b92ed9ca68 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_b92ed9ca68(state, local_t2p_l37231_c58aa2c3fd_0, local_t2p_l37232_3344290ed7_1) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_b92ed9ca68"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_b92ed9ca68, unit_55b411a462a0, unit_a28d0c353178, unit_a3f5c78ce292, unit_e775cce15a84
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_b92ed9ca68:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_f as unit_55b411a462a0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_e as unit_e775cce15a84
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_b92ed9ca68 = True
    with state._heap.frame(state, (local_t2p_l37231_c58aa2c3fd_0, local_t2p_l37232_3344290ed7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l37232_3344290ed7_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l37232_3344290ed7_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l37231_c58aa2c3fd_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _storage._copy_722c8d56560652(value_10, False)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        def value_13(capture0):
                            def invoke(argument1):
                                return unit_55b411a462a0.fn_t2p_main__desktop_bindings_window_ts_t2p_47d766601b(state, capture0, _Cell(argument1))
                            def clone():
                                value_14 = capture0.get()
                                value_15 = _storage._copy_722c8d56560652(value_14, True)
                                value_16 = _Cell(value_15)
                                return value_13(value_16)
                            return _Function(unit_55b411a462a0.fn_t2p_main__desktop_bindings_window_ts_t2p_47d766601b, invoke, clone, state._function_code(unit_55b411a462a0.fn_t2p_main__desktop_bindings_window_ts_t2p_47d766601b), (state, capture0,))
                        value_17 = _roots.keep(value_13(value_12))
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_18)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_20 = local_t2p_l37232_3344290ed7_1.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l37231_c58aa2c3fd_0.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _storage._copy_722c8d56560652(value_22, False)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        def value_25(capture0):
                            def invoke(argument1):
                                return unit_e775cce15a84.fn_t2p_main__desktop_bindings_window_ts_t2p_177662e4e2(state, capture0, _Cell(argument1))
                            def clone():
                                value_26 = capture0.get()
                                value_27 = _storage._copy_722c8d56560652(value_26, True)
                                value_28 = _Cell(value_27)
                                return value_25(value_28)
                            return _Function(unit_e775cce15a84.fn_t2p_main__desktop_bindings_window_ts_t2p_177662e4e2, invoke, clone, state._function_code(unit_e775cce15a84.fn_t2p_main__desktop_bindings_window_ts_t2p_177662e4e2), (state, capture0,))
                        value_29 = _roots.keep(value_25(value_24))
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_21, value_30)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_7b96d3e82f = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_7b96d3e82f(state, local_t2p_l37241_c6fca96711_0, local_t2p_l37242_4270fb763b_1, local_t2p_l37243_a6507a19c4_2):
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_7b96d3e82f"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_7b96d3e82f, unit_51fda80c043a, unit_a28d0c353178, unit_cddd78860b9d
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_7b96d3e82f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_d as unit_cddd78860b9d
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_7b96d3e82f = True
    with state._heap.frame(state, (local_t2p_l37241_c6fca96711_0, local_t2p_l37242_4270fb763b_1, local_t2p_l37243_a6507a19c4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l37242_4270fb763b_1.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _storage._copy_722c8d56560652(value_4, False)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l37243_a6507a19c4_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_6, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l37244_9eeee26365_9 = value_9
                _roots.scopes[-1].append(local_t2p_l37244_9eeee26365_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_13 = local_t2p_l37244_9eeee26365_9
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell("@t2:async:1258:1260:parameterInput")
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l37243_a6507a19c4_2.get()
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(0.0)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_14, value_15, value_20)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_22 = local_t2p_l37244_9eeee26365_9
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell("id_1258")
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell("id")
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(True)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_23, value_24, value_25, value_26)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_28 = local_t2p_l37244_9eeee26365_9
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l37241_c6fca96711_0.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _storage._copy_722c8d56560652(value_30, False)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            def value_33(capture0):
                                def invoke(argument1):
                                    return unit_cddd78860b9d.fn_t2p_main__desktop_bindings_window_ts_t2p_fd4716dfc5(state, capture0, _Cell(argument1))
                                def clone():
                                    value_34 = capture0.get()
                                    value_35 = _storage._copy_722c8d56560652(value_34, True)
                                    value_36 = _Cell(value_35)
                                    return value_33(value_36)
                                return _Function(unit_cddd78860b9d.fn_t2p_main__desktop_bindings_window_ts_t2p_fd4716dfc5, invoke, clone, state._function_code(unit_cddd78860b9d.fn_t2p_main__desktop_bindings_window_ts_t2p_fd4716dfc5), (state, capture0,))
                            value_37 = _roots.keep(value_33(value_32))
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_29, value_38)
                            _stmt_stack[-1].append(value_39)
                            raise _Return(value_39)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_12:
                        if value_12.type_key == "_exception_722c8d56560652":
                            with _roots.heap.scope_context:
                                local_t2p_l37245_92c388eb97_39 = _roots.bind(_Cell(value_12.value))
                                _stmt_stack.append([])
                                try:
                                    value_41 = local_t2p_l37244_9eeee26365_9
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l37245_92c388eb97_39.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _storage._copy_722c8d56560652(value_43, False)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_42, value_45)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_47 = local_t2p_l37244_9eeee26365_9
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    raise _Return(value_49)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_12:
                    value_11 = value_12
                if not isinstance(value_11, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_11):
                            pass
                    except BaseException as value_12:
                        value_11 = value_12
                if value_11 is not None:
                    raise value_11
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_98883f0d15 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_98883f0d15(state, local_t2p_l37353_86826aeec8_0, local_t2p_l37354_c998f9d886_1, local_t2p_l37355_604a962bc6_2, local_t2p_l37356_3dca0ace22_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_98883f0d15"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_98883f0d15, unit_1e91cc601b85, unit_a28d0c353178, unit_a3f5c78ce292, unit_c50c74c6b8ce
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_98883f0d15:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_5 as unit_1e91cc601b85
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_7 as unit_c50c74c6b8ce
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_98883f0d15 = True
    with state._heap.frame(state, (local_t2p_l37353_86826aeec8_0, local_t2p_l37354_c998f9d886_1, local_t2p_l37355_604a962bc6_2, local_t2p_l37356_3dca0ace22_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37356_3dca0ace22_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_8)
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l37356_3dca0ace22_3.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l37353_86826aeec8_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _storage._copy_722c8d56560652(value_12, False)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l37354_c998f9d886_1.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l37355_604a962bc6_2.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        def value_21(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_c50c74c6b8ce.fn_t2p_main__desktop_bindings_window_ts_t2p_b84b6137c6(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_22 = capture0.get()
                                value_23 = _storage._copy_722c8d56560652(value_22, True)
                                value_24 = _Cell(value_23)
                                value_25 = capture1.get()
                                value_26 = _storage._copy_722c8d56560652(value_25, True)
                                value_27 = _Cell(value_26)
                                value_28 = capture2.get()
                                value_29 = _storage._copy_722c8d56560652(value_28, True)
                                value_30 = _Cell(value_29)
                                return value_21(value_24, value_27, value_30)
                            return _Function(unit_c50c74c6b8ce.fn_t2p_main__desktop_bindings_window_ts_t2p_b84b6137c6, invoke, clone, state._function_code(unit_c50c74c6b8ce.fn_t2p_main__desktop_bindings_window_ts_t2p_b84b6137c6), (state, capture0, capture1, capture2,))
                        value_31 = _roots.keep(value_21(value_14, value_17, value_20))
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_32)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_34 = local_t2p_l37356_3dca0ace22_3.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l37353_86826aeec8_0.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _storage._copy_722c8d56560652(value_36, False)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l37354_c998f9d886_1.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _storage._copy_722c8d56560652(value_39, False)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l37355_604a962bc6_2.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _storage._copy_722c8d56560652(value_42, False)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        def value_45(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_1e91cc601b85.fn_t2p_main__desktop_bindings_window_ts_t2p_b888f90f30(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_46 = capture0.get()
                                value_47 = _storage._copy_722c8d56560652(value_46, True)
                                value_48 = _Cell(value_47)
                                value_49 = capture1.get()
                                value_50 = _storage._copy_722c8d56560652(value_49, True)
                                value_51 = _Cell(value_50)
                                value_52 = capture2.get()
                                value_53 = _storage._copy_722c8d56560652(value_52, True)
                                value_54 = _Cell(value_53)
                                return value_45(value_48, value_51, value_54)
                            return _Function(unit_1e91cc601b85.fn_t2p_main__desktop_bindings_window_ts_t2p_b888f90f30, invoke, clone, state._function_code(unit_1e91cc601b85.fn_t2p_main__desktop_bindings_window_ts_t2p_b888f90f30), (state, capture0, capture1, capture2,))
                        value_55 = _roots.keep(value_45(value_38, value_41, value_44))
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_35, value_56)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_309dc2a4a8 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_309dc2a4a8(state, local_t2p_l37377_4cf6a4437c_0, local_t2p_l37378_2a1d893c2a_1, local_t2p_l37379_d576227a8e_2, local_t2p_l37380_0e814192e7_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_309dc2a4a8"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_309dc2a4a8, unit_a28d0c353178
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_309dc2a4a8:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_309dc2a4a8 = True
    with state._heap.frame(state, (local_t2p_l37377_4cf6a4437c_0, local_t2p_l37378_2a1d893c2a_1, local_t2p_l37379_d576227a8e_2, local_t2p_l37380_0e814192e7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37380_0e814192e7_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l37380_0e814192e7_3.get()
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
