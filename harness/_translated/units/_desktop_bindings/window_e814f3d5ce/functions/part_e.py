# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_5bdcd921c0 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_5bdcd921c0(state):
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_5bdcd921c0"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_5bdcd921c0, unit_10ecf5643ac8, unit_5f1acd6a945c, unit_c3b156efb70d
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_5bdcd921c0:
        from harness._translated.units._desktop_bindings import window_e814f3d5ce as unit_10ecf5643ac8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_8 as unit_c3b156efb70d
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_5bdcd921c0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("originalWindowOperations")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global_t2p_main__desktop_bindings_window_ts_t2p_329036a157.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("originalWindowOperations_16")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return unit_c3b156efb70d.fn_t2p_main__desktop_bindings_window_ts_t2p_6f5939d3d2(state)
                    def clone():
                        return value_5()
                    return _Function(unit_c3b156efb70d.fn_t2p_main__desktop_bindings_window_ts_t2p_6f5939d3d2, invoke, clone, state._function_code(unit_c3b156efb70d.fn_t2p_main__desktop_bindings_window_ts_t2p_6f5939d3d2), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l37071_a2f3547502_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l37071_a2f3547502_10
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_027fd6c3dd = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_027fd6c3dd(state, local_t2p_l37091_dd985598cd_0, local_t2p_l37092_339326819a_1, local_t2p_l37093_531c57bb76_2) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_027fd6c3dd"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_027fd6c3dd, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d2a42a20f141, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_027fd6c3dd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_0 as unit_d2a42a20f141
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_027fd6c3dd = True
    with state._heap.frame(state, (local_t2p_l37091_dd985598cd_0, local_t2p_l37092_339326819a_1, local_t2p_l37093_531c57bb76_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l37093_531c57bb76_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l37091_dd985598cd_0.get()
                        value_7 = _storage._copy_722c8d56560652(value_6, False)
                        local_t2p_l37094_5bf4d0ffed_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l37094_5bf4d0ffed_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = local_t2p_l37094_5bf4d0ffed_7
                    value_10 = _storage._read_tag_722c8d56560652(value_9, _roots.operands[-1])
                    value_11 = value_10 == 0
                    value_12 = value_11
                    if not value_11:
                        value_13 = local_t2p_l37094_5bf4d0ffed_7
                        value_14 = _storage._read_tag_722c8d56560652(value_13, _roots.operands[-1])
                        value_15 = value_14 == 1
                        value_12 = value_15
                    if value_12:
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_17)
                        value_16 = value_17
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_18 = local_t2p_l37094_5bf4d0ffed_7
                                value_19 = _storage._copy_722c8d56560652(value_18, False)
                                local_t2p_l37095_5a7a7f8ed9_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l37095_5a7a7f8ed9_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l37095_5a7a7f8ed9_19
                                value_22 = _storage._copy_722c8d56560652(value_21, False)
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = "report"
                                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_23, value_26)
                                _stmt_stack[-1].append(value_27)
                                local_t2p_l37096_9969d9d393_27 = value_27
                                _roots.scopes[-1].append(local_t2p_l37096_9969d9d393_27)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_29 = local_t2p_l37095_5a7a7f8ed9_19
                                value_30 = _storage._copy_722c8d56560652(value_29, False)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l37096_9969d9d393_27
                                value_33 = _storage._copy_722c8d56560652(value_32, False)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_31, value_34)
                                _stmt_stack[-1].append(value_35)
                                local_t2p_l37097_4135ee81d4_35 = value_35
                                _roots.scopes[-1].append(local_t2p_l37097_4135ee81d4_35)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_37 = local_t2p_l37097_4135ee81d4_35
                            value_38 = _storage._copy_722c8d56560652(value_37, False)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l37095_5a7a7f8ed9_19
                            value_41 = _storage._copy_722c8d56560652(value_40, False)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l37096_9969d9d393_27
                            value_44 = _storage._copy_722c8d56560652(value_43, False)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_46 = local_t2p_l37093_531c57bb76_2.get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell("event_369")
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_47, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _roots.keep(_Vector([value_50], 1))
                                    local_t2p_l37098_de580cf58a_51 = _roots.bind(_Cell(value_51))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_53 = _roots.keep(local_t2p_l37098_de580cf58a_51)
                                value_54 = value_53
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_39, value_42, value_45, value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = value_56
                        value_16 = value_57
                    value_58 = _roots.keep(value_16)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_59)
            except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l37093_531c57bb76_2.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l37091_dd985598cd_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _storage._copy_722c8d56560652(value_63, False)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l37092_339326819a_1.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                def value_68(capture0, capture1):
                    def invoke(argument2):
                        return unit_d2a42a20f141.fn_t2p_main__desktop_bindings_window_ts_t2p_6d66ea5f35(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_69 = capture0.get()
                        value_70 = _storage._copy_722c8d56560652(value_69, True)
                        value_71 = _Cell(value_70)
                        value_72 = capture1.get()
                        value_73 = _Cell(value_72)
                        return value_68(value_71, value_73)
                    return _Function(unit_d2a42a20f141.fn_t2p_main__desktop_bindings_window_ts_t2p_6d66ea5f35, invoke, clone, state._function_code(unit_d2a42a20f141.fn_t2p_main__desktop_bindings_window_ts_t2p_6d66ea5f35), (state, capture0, capture1,))
                value_74 = _roots.keep(value_68(value_65, value_67))
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_62, value_75)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_999e2fd01a = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_999e2fd01a(state, local_t2p_l37143_e9418e8451_0, local_t2p_l37144_db94988ade_1, local_t2p_l37145_c563b57d60_2, local_t2p_l37146_be45abfe70_3):
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_999e2fd01a"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_999e2fd01a, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e99ee3ce0b9d
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_999e2fd01a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_electron.runtime.units.runtime_source import electron_main_globals_fbd14a3b50 as unit_e99ee3ce0b9d
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_999e2fd01a = True
    with state._heap.frame(state, (local_t2p_l37143_e9418e8451_0, local_t2p_l37144_db94988ade_1, local_t2p_l37145_c563b57d60_2, local_t2p_l37146_be45abfe70_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("Promise")
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(True)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_e99ee3ce0b9d.fn_t2p_rt_electron_main_globals_ts_jsElectr_cd6b28a843(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l37147_1ddd768fe9_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l37147_1ddd768fe9_7)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_9 = local_t2p_l37147_1ddd768fe9_7
                        value_10 = _storage._copy_722c8d56560652(value_9, False)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "resolve"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l37148_3c07651bb9_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l37148_3c07651bb9_15)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_17 = local_t2p_l37147_1ddd768fe9_7
                        value_18 = _storage._copy_722c8d56560652(value_17, False)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l37148_3c07651bb9_15
                        value_21 = _storage._copy_722c8d56560652(value_20, False)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l37149_61d782d93b_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l37149_61d782d93b_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l37149_61d782d93b_23
                    value_26 = _storage._copy_722c8d56560652(value_25, False)
                    _stmt_stack[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l37147_1ddd768fe9_7
                    value_29 = _storage._copy_722c8d56560652(value_28, False)
                    _stmt_stack[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l37148_3c07651bb9_15
                    value_32 = _storage._copy_722c8d56560652(value_31, False)
                    _stmt_stack[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_34 = local_t2p_l37143_e9418e8451_0.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _roots.keep(_Vector([value_37], 1))
                            local_t2p_l37150_27aae62c72_38 = _roots.bind(_Cell(value_38))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l37150_27aae62c72_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_27, value_30, value_33, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = value_43
                _roots.operands[0].append(value_44)
                return value_44
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_34c894ce82 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_34c894ce82(state, local_t2p_l37197_7b7a64a986_0, local_t2p_l37198_36724100e4_1, local_t2p_l37199_46109d774a_2, local_t2p_l37200_275b6e559e_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_34c894ce82"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_34c894ce82, unit_1c5c281f5933, unit_a28d0c353178, unit_a3f5c78ce292, unit_d2a42a20f141
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_34c894ce82:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_9 as unit_1c5c281f5933
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_0 as unit_d2a42a20f141
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_34c894ce82 = True
    with state._heap.frame(state, (local_t2p_l37197_7b7a64a986_0, local_t2p_l37198_36724100e4_1, local_t2p_l37199_46109d774a_2, local_t2p_l37200_275b6e559e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37200_275b6e559e_3.get()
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
                        value_10 = local_t2p_l37200_275b6e559e_3.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l37197_7b7a64a986_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _storage._copy_722c8d56560652(value_12, False)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l37198_36724100e4_1.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _storage._copy_722c8d56560652(value_15, False)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l37199_46109d774a_2.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        def value_21(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_1c5c281f5933.fn_t2p_main__desktop_bindings_window_ts_t2p_fab83f4223(state, capture0, capture1, capture2, _Cell(argument3))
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
                            return _Function(unit_1c5c281f5933.fn_t2p_main__desktop_bindings_window_ts_t2p_fab83f4223, invoke, clone, state._function_code(unit_1c5c281f5933.fn_t2p_main__desktop_bindings_window_ts_t2p_fab83f4223), (state, capture0, capture1, capture2,))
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
                        value_34 = local_t2p_l37200_275b6e559e_3.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l37197_7b7a64a986_0.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _storage._copy_722c8d56560652(value_36, False)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l37198_36724100e4_1.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _storage._copy_722c8d56560652(value_39, False)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l37199_46109d774a_2.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _storage._copy_722c8d56560652(value_42, False)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        def value_45(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_d2a42a20f141.fn_t2p_main__desktop_bindings_window_ts_t2p_d7ebafcef6(state, capture0, capture1, capture2, _Cell(argument3))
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
                            return _Function(unit_d2a42a20f141.fn_t2p_main__desktop_bindings_window_ts_t2p_d7ebafcef6, invoke, clone, state._function_code(unit_d2a42a20f141.fn_t2p_main__desktop_bindings_window_ts_t2p_d7ebafcef6), (state, capture0, capture1, capture2,))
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_177662e4e2 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_177662e4e2(state, local_t2p_l37220_aa391a3b31_0, local_t2p_l37221_c86b23296e_1) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_177662e4e2"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_177662e4e2, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c3b156efb70d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_177662e4e2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_8 as unit_c3b156efb70d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_177662e4e2 = True
    with state._heap.frame(state, (local_t2p_l37220_aa391a3b31_0, local_t2p_l37221_c86b23296e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l37221_c86b23296e_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l37220_aa391a3b31_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _storage._copy_722c8d56560652(value_5, False)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("account")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l37222_1de38b156c_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l37222_1de38b156c_9)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_11 = local_t2p_l37222_1de38b156c_9
                        value_12 = _storage._copy_722c8d56560652(value_11, False)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "cancel"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l37223_629331f919_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l37223_629331f919_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l37222_1de38b156c_9
                        value_20 = _storage._copy_722c8d56560652(value_19, False)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l37223_629331f919_17
                        value_23 = _storage._copy_722c8d56560652(value_22, False)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_21, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l37224_baba9eca59_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l37224_baba9eca59_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l37224_baba9eca59_25
                    value_28 = _storage._copy_722c8d56560652(value_27, False)
                    _stmt_stack[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l37222_1de38b156c_9
                    value_31 = _storage._copy_722c8d56560652(value_30, False)
                    _stmt_stack[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l37223_629331f919_17
                    value_34 = _storage._copy_722c8d56560652(value_33, False)
                    _stmt_stack[-1].append(value_34)
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_36 = local_t2p_l37221_c86b23296e_1.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("id_1258")
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_37, value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _roots.keep(_Vector([value_40], 1))
                            local_t2p_l37225_1530ad4805_41 = _roots.bind(_Cell(value_41))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_43 = _roots.keep(local_t2p_l37225_1530ad4805_41)
                        value_44 = value_43
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_29, value_32, value_35, value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = value_46
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_48)
            except (_Return, _Thrown) as _stmt_error:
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
                value_50 = local_t2p_l37221_c86b23296e_1.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l37220_aa391a3b31_0.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _storage._copy_722c8d56560652(value_52, False)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                def value_55(capture0):
                    def invoke(argument1):
                        return unit_c3b156efb70d.fn_t2p_main__desktop_bindings_window_ts_t2p_6ed5ede211(state, capture0, _Cell(argument1))
                    def clone():
                        value_56 = capture0.get()
                        value_57 = _storage._copy_722c8d56560652(value_56, True)
                        value_58 = _Cell(value_57)
                        return value_55(value_58)
                    return _Function(unit_c3b156efb70d.fn_t2p_main__desktop_bindings_window_ts_t2p_6ed5ede211, invoke, clone, state._function_code(unit_c3b156efb70d.fn_t2p_main__desktop_bindings_window_ts_t2p_6ed5ede211), (state, capture0,))
                value_59 = _roots.keep(value_55(value_54))
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_51, value_60)
            except (_Return, _Thrown) as _stmt_error:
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
