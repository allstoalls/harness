# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_71c80d6252 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_71c80d6252(state, local_t2p_l37134_dcad21bb20_0, local_t2p_l37135_e196b3efcd_1, local_t2p_l37136_006b36c898_2) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_71c80d6252"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_71c80d6252, unit_8eb27bc6fd63, unit_a28d0c353178
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_71c80d6252:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_b as unit_8eb27bc6fd63
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_71c80d6252 = True
    with state._heap.frame(state, (local_t2p_l37134_dcad21bb20_0, local_t2p_l37135_e196b3efcd_1, local_t2p_l37136_006b36c898_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l37136_006b36c898_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l37136_006b36c898_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("@t2:async:293:305:parameterInput")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l37136_006b36c898_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l37134_dcad21bb20_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l37135_e196b3efcd_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1):
                    def invoke(argument2):
                        return unit_8eb27bc6fd63.fn_t2p_main__desktop_bindings_window_ts_t2p_d46738e738(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _storage._copy_722c8d56560652(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture1.get()
                        value_24 = _Cell(value_23)
                        return value_19(value_22, value_24)
                    return _Function(unit_8eb27bc6fd63.fn_t2p_main__desktop_bindings_window_ts_t2p_d46738e738, invoke, clone, state._function_code(unit_8eb27bc6fd63.fn_t2p_main__desktop_bindings_window_ts_t2p_d46738e738), (state, capture0, capture1,))
                value_25 = _roots.keep(value_19(value_16, value_18))
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_26)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_acfc838879 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_acfc838879(state, local_t2p_l37188_9445099c42_0, local_t2p_l37189_16b9e3a2f1_1, local_t2p_l37190_3854dcec89_2, local_t2p_l37191_d4f8e6bd57_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_acfc838879"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_acfc838879, unit_a28d0c353178
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_acfc838879:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_acfc838879 = True
    with state._heap.frame(state, (local_t2p_l37188_9445099c42_0, local_t2p_l37189_16b9e3a2f1_1, local_t2p_l37190_3854dcec89_2, local_t2p_l37191_d4f8e6bd57_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37191_d4f8e6bd57_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l37191_d4f8e6bd57_3.get()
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_fab83f4223 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_fab83f4223(state, local_t2p_l37192_fe8bc5e4d6_0, local_t2p_l37193_4022f5c8a2_1, local_t2p_l37194_5b7c56f3c2_2, local_t2p_l37195_8f6d9f396b_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_fab83f4223"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_fab83f4223, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_e99ee3ce0b9d
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_fab83f4223:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_electron.runtime.units.runtime_source import electron_main_globals_fbd14a3b50 as unit_e99ee3ce0b9d
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_fab83f4223 = True
    with state._heap.frame(state, (local_t2p_l37192_fe8bc5e4d6_0, local_t2p_l37193_4022f5c8a2_1, local_t2p_l37194_5b7c56f3c2_2, local_t2p_l37195_8f6d9f396b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37195_8f6d9f396b_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("Error")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_e99ee3ce0b9d.fn_t2p_rt_electron_main_globals_ts_jsElectr_cd6b28a843(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = "desktop welcome: backend unavailable"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        value_13 = _Cell(value_12)
                        value_14 = _Vector([value_13], 1)
                        local_t2p_l37196_0362191790_14 = _roots.bind(_Cell(value_14))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l37196_0362191790_14)
                    value_17 = value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_10, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = local_t2p_l37195_8f6d9f396b_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l37192_fe8bc5e4d6_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _storage._copy_722c8d56560652(value_24, False)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l37193_4022f5c8a2_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _storage._copy_722c8d56560652(value_27, False)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l37194_5b7c56f3c2_2.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _storage._copy_722c8d56560652(value_30, False)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                def value_33(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_t2p_main__desktop_bindings_window_ts_t2p_acfc838879(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_34 = capture0.get()
                        value_35 = _storage._copy_722c8d56560652(value_34, True)
                        value_36 = _Cell(value_35)
                        value_37 = capture1.get()
                        value_38 = _storage._copy_722c8d56560652(value_37, True)
                        value_39 = _Cell(value_38)
                        value_40 = capture2.get()
                        value_41 = _storage._copy_722c8d56560652(value_40, True)
                        value_42 = _Cell(value_41)
                        return value_33(value_36, value_39, value_42)
                    return _Function(fn_t2p_main__desktop_bindings_window_ts_t2p_acfc838879, invoke, clone, state._function_code(fn_t2p_main__desktop_bindings_window_ts_t2p_acfc838879), (state, capture0, capture1, capture2,))
                value_43 = _roots.keep(value_33(value_26, value_29, value_32))
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_44)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_c071b04d35 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_c071b04d35(state, local_t2p_l37276_e4f38594bf_0, local_t2p_l37277_3863297909_1, local_t2p_l37278_ab25e72cc4_2, local_t2p_l37279_21b6b67d30_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_c071b04d35"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_c071b04d35, unit_253d8bd39d4a, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_c071b04d35:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_1 as unit_253d8bd39d4a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_c071b04d35 = True
    with state._heap.frame(state, (local_t2p_l37276_e4f38594bf_0, local_t2p_l37277_3863297909_1, local_t2p_l37278_ab25e72cc4_2, local_t2p_l37279_21b6b67d30_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37279_21b6b67d30_3.get()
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
                        value_10 = local_t2p_l37279_21b6b67d30_3.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l37276_e4f38594bf_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _storage._copy_722c8d56560652(value_12, False)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l37277_3863297909_1.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l37278_ab25e72cc4_2.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        def value_21(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_253d8bd39d4a.fn_t2p_main__desktop_bindings_window_ts_t2p_61f7600aaa(state, capture0, capture1, capture2, _Cell(argument3))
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
                            return _Function(unit_253d8bd39d4a.fn_t2p_main__desktop_bindings_window_ts_t2p_61f7600aaa, invoke, clone, state._function_code(unit_253d8bd39d4a.fn_t2p_main__desktop_bindings_window_ts_t2p_61f7600aaa), (state, capture0, capture1, capture2,))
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
                        value_34 = local_t2p_l37279_21b6b67d30_3.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l37276_e4f38594bf_0.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _storage._copy_722c8d56560652(value_36, False)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l37277_3863297909_1.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _storage._copy_722c8d56560652(value_39, False)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l37278_ab25e72cc4_2.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _storage._copy_722c8d56560652(value_42, False)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        def value_45(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_253d8bd39d4a.fn_t2p_main__desktop_bindings_window_ts_t2p_8e2ea3cf37(state, capture0, capture1, capture2, _Cell(argument3))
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
                            return _Function(unit_253d8bd39d4a.fn_t2p_main__desktop_bindings_window_ts_t2p_8e2ea3cf37, invoke, clone, state._function_code(unit_253d8bd39d4a.fn_t2p_main__desktop_bindings_window_ts_t2p_8e2ea3cf37), (state, capture0, capture1, capture2,))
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_e4c153dffe = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_e4c153dffe(state, local_t2p_l37327_c836e1e673_0, local_t2p_l37328_15b2fe6f66_1, local_t2p_l37329_fa956051ee_2, local_t2p_l37330_e3db3dafbd_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_e4c153dffe"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_e4c153dffe, unit_a28d0c353178
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_e4c153dffe:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_e4c153dffe = True
    with state._heap.frame(state, (local_t2p_l37327_c836e1e673_0, local_t2p_l37328_15b2fe6f66_1, local_t2p_l37329_fa956051ee_2, local_t2p_l37330_e3db3dafbd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37330_e3db3dafbd_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l37330_e3db3dafbd_3.get()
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_be334ea31b = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_be334ea31b(state, local_t2p_l37365_3e928778dd_0, local_t2p_l37366_9651023eed_1, local_t2p_l37367_dc51e88e3e_2, local_t2p_l37368_400542a2f3_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_be334ea31b"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_be334ea31b, unit_55b411a462a0, unit_a28d0c353178
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_be334ea31b:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_f as unit_55b411a462a0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_be334ea31b = True
    with state._heap.frame(state, (local_t2p_l37365_3e928778dd_0, local_t2p_l37366_9651023eed_1, local_t2p_l37367_dc51e88e3e_2, local_t2p_l37368_400542a2f3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37368_400542a2f3_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l37368_400542a2f3_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l37365_3e928778dd_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _storage._copy_722c8d56560652(value_11, False)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l37366_9651023eed_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _storage._copy_722c8d56560652(value_14, False)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l37367_dc51e88e3e_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                def value_20(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_55b411a462a0.fn_t2p_main__desktop_bindings_window_ts_t2p_b3f878c575(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_21 = capture0.get()
                        value_22 = _storage._copy_722c8d56560652(value_21, True)
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _storage._copy_722c8d56560652(value_24, True)
                        value_26 = _Cell(value_25)
                        value_27 = capture2.get()
                        value_28 = _storage._copy_722c8d56560652(value_27, True)
                        value_29 = _Cell(value_28)
                        return value_20(value_23, value_26, value_29)
                    return _Function(unit_55b411a462a0.fn_t2p_main__desktop_bindings_window_ts_t2p_b3f878c575, invoke, clone, state._function_code(unit_55b411a462a0.fn_t2p_main__desktop_bindings_window_ts_t2p_b3f878c575), (state, capture0, capture1, capture2,))
                value_30 = _roots.keep(value_20(value_13, value_16, value_19))
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_6, value_10, value_31)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_c48b841e1a = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_c48b841e1a(state, local_t2p_l37395_617e7c5e95_0, local_t2p_l37396_9c369d470a_1, local_t2p_l37397_5a7f3ae06e_2, local_t2p_l37398_3e3fc325ed_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_c48b841e1a"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_c48b841e1a, unit_a28d0c353178, unit_c3b156efb70d
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_c48b841e1a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_8 as unit_c3b156efb70d
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_c48b841e1a = True
    with state._heap.frame(state, (local_t2p_l37395_617e7c5e95_0, local_t2p_l37396_9c369d470a_1, local_t2p_l37397_5a7f3ae06e_2, local_t2p_l37398_3e3fc325ed_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37398_3e3fc325ed_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("saved_1993")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("saved")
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
                value_11 = local_t2p_l37398_3e3fc325ed_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l37395_617e7c5e95_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l37396_9c369d470a_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l37397_5a7f3ae06e_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                def value_22(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_c3b156efb70d.fn_t2p_main__desktop_bindings_window_ts_t2p_cc73d13b67(state, capture0, capture1, capture2, _Cell(argument3))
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
                    return _Function(unit_c3b156efb70d.fn_t2p_main__desktop_bindings_window_ts_t2p_cc73d13b67, invoke, clone, state._function_code(unit_c3b156efb70d.fn_t2p_main__desktop_bindings_window_ts_t2p_cc73d13b67), (state, capture0, capture1, capture2,))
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
