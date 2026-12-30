# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_22e1f4a722 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_22e1f4a722(state, local_t2p_l37233_9fada50760_0, local_t2p_l37234_107b0c7658_1) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_22e1f4a722"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_22e1f4a722, unit_a28d0c353178, unit_c5fed1039dd5, unit_d2a42a20f141, unit_d79bc5f7d0bd, unit_e99ee3ce0b9d
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_22e1f4a722:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_0 as unit_d2a42a20f141
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_electron.runtime.units.runtime_source import electron_main_globals_fbd14a3b50 as unit_e99ee3ce0b9d
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_22e1f4a722 = True
    with state._heap.frame(state, (local_t2p_l37233_9fada50760_0, local_t2p_l37234_107b0c7658_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l37234_107b0c7658_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l37233_9fada50760_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("undefined")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_e99ee3ce0b9d.fn_t2p_rt_electron_main_globals_ts_jsElectr_cd6b28a843(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_7, value_11)
                value_13 = value_12
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l37234_107b0c7658_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l37233_9fada50760_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                def value_22(capture0):
                    def invoke(argument1):
                        return unit_d2a42a20f141.fn_t2p_main__desktop_bindings_window_ts_t2p_b92ed9ca68(state, capture0, _Cell(argument1))
                    def clone():
                        value_23 = capture0.get()
                        value_24 = _storage._copy_722c8d56560652(value_23, True)
                        value_25 = _Cell(value_24)
                        return value_22(value_25)
                    return _Function(unit_d2a42a20f141.fn_t2p_main__desktop_bindings_window_ts_t2p_b92ed9ca68, invoke, clone, state._function_code(unit_d2a42a20f141.fn_t2p_main__desktop_bindings_window_ts_t2p_b92ed9ca68), (state, capture0,))
                value_26 = _roots.keep(value_22(value_21))
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_27)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_8e2ea3cf37 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_8e2ea3cf37(state, local_t2p_l37254_28555f08ec_0, local_t2p_l37255_391a2bf875_1, local_t2p_l37256_3bbff2859a_2, local_t2p_l37257_faffff0960_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_8e2ea3cf37"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_8e2ea3cf37, unit_1e91cc601b85, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_8e2ea3cf37:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_5 as unit_1e91cc601b85
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_8e2ea3cf37 = True
    with state._heap.frame(state, (local_t2p_l37254_28555f08ec_0, local_t2p_l37255_391a2bf875_1, local_t2p_l37256_3bbff2859a_2, local_t2p_l37257_faffff0960_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37257_faffff0960_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l37255_391a2bf875_1.get()
                        value_8 = _storage._copy_722c8d56560652(value_7, False)
                        local_t2p_l37258_099a8203ad_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l37258_099a8203ad_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l37258_099a8203ad_8
                        value_11 = _storage._copy_722c8d56560652(value_10, False)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "writeText"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l37259_fb756f09e1_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l37259_fb756f09e1_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l37258_099a8203ad_8
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l37259_fb756f09e1_16
                        value_22 = _storage._copy_722c8d56560652(value_21, False)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_20, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l37260_02cd192277_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l37260_02cd192277_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l37260_02cd192277_24
                    value_27 = _storage._copy_722c8d56560652(value_26, False)
                    _stmt_stack[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l37258_099a8203ad_8
                    value_30 = _storage._copy_722c8d56560652(value_29, False)
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l37259_fb756f09e1_16
                    value_33 = _storage._copy_722c8d56560652(value_32, False)
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_35 = local_t2p_l37256_3bbff2859a_2.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _storage._copy_722c8d56560652(value_35, False)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_40 = local_t2p_l37257_faffff0960_3.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell("state_1485")
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_41, value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell("attempt")
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell("authorizeUrl")
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_47, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _roots.keep(_Vector([value_50], 1))
                                    local_t2p_l37261_7c5bc0b530_51 = _roots.bind(_Cell(value_51))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_53 = _roots.keep(local_t2p_l37261_7c5bc0b530_51)
                                value_54 = value_53
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell("platformLoginUrl")
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(True)
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_37, value_39, value_55, value_56, value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _roots.keep(_Vector([value_59], 1))
                            local_t2p_l37262_98b0d6ae98_60 = _roots.bind(_Cell(value_60))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_62 = _roots.keep(local_t2p_l37262_98b0d6ae98_60)
                        value_63 = value_62
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_31, value_34, value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = value_65
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_67)
            except (_Return, _Thrown) as _stmt_error:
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
                value_69 = local_t2p_l37257_faffff0960_3.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l37254_28555f08ec_0.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _storage._copy_722c8d56560652(value_71, False)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l37255_391a2bf875_1.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _storage._copy_722c8d56560652(value_74, False)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l37256_3bbff2859a_2.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _storage._copy_722c8d56560652(value_77, False)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                def value_80(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_1e91cc601b85.fn_t2p_main__desktop_bindings_window_ts_t2p_73027770ea(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_81 = capture0.get()
                        value_82 = _storage._copy_722c8d56560652(value_81, True)
                        value_83 = _Cell(value_82)
                        value_84 = capture1.get()
                        value_85 = _storage._copy_722c8d56560652(value_84, True)
                        value_86 = _Cell(value_85)
                        value_87 = capture2.get()
                        value_88 = _storage._copy_722c8d56560652(value_87, True)
                        value_89 = _Cell(value_88)
                        return value_80(value_83, value_86, value_89)
                    return _Function(unit_1e91cc601b85.fn_t2p_main__desktop_bindings_window_ts_t2p_73027770ea, invoke, clone, state._function_code(unit_1e91cc601b85.fn_t2p_main__desktop_bindings_window_ts_t2p_73027770ea), (state, capture0, capture1, capture2,))
                value_90 = _roots.keep(value_80(value_73, value_76, value_79))
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_70, value_91)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_61f7600aaa = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_61f7600aaa(state, local_t2p_l37272_103df99d86_0, local_t2p_l37273_cdfe6366c1_1, local_t2p_l37274_d9283bc210_2, local_t2p_l37275_83e43ef616_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_61f7600aaa"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_61f7600aaa, unit_8eb27bc6fd63, unit_a28d0c353178
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_61f7600aaa:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_b as unit_8eb27bc6fd63
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_61f7600aaa = True
    with state._heap.frame(state, (local_t2p_l37272_103df99d86_0, local_t2p_l37273_cdfe6366c1_1, local_t2p_l37274_d9283bc210_2, local_t2p_l37275_83e43ef616_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37275_83e43ef616_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l37272_103df99d86_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l37273_cdfe6366c1_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l37274_d9283bc210_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_8eb27bc6fd63.fn_t2p_main__desktop_bindings_window_ts_t2p_cc47019e10(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_17 = capture0.get()
                        value_18 = _storage._copy_722c8d56560652(value_17, True)
                        value_19 = _Cell(value_18)
                        value_20 = capture1.get()
                        value_21 = _storage._copy_722c8d56560652(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture2.get()
                        value_24 = _storage._copy_722c8d56560652(value_23, True)
                        value_25 = _Cell(value_24)
                        return value_16(value_19, value_22, value_25)
                    return _Function(unit_8eb27bc6fd63.fn_t2p_main__desktop_bindings_window_ts_t2p_cc47019e10, invoke, clone, state._function_code(unit_8eb27bc6fd63.fn_t2p_main__desktop_bindings_window_ts_t2p_cc47019e10), (state, capture0, capture1, capture2,))
                value_26 = _roots.keep(value_16(value_9, value_12, value_15))
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_27)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_90c92006e4 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_90c92006e4(state, local_t2p_l37287_38e99227f8_0, local_t2p_l37288_3803d5a775_1, local_t2p_l37289_cdc21069ee_2, local_t2p_l37290_8d0502953c_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_90c92006e4"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_90c92006e4, unit_1e91cc601b85, unit_a28d0c353178
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_90c92006e4:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_5 as unit_1e91cc601b85
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_90c92006e4 = True
    with state._heap.frame(state, (local_t2p_l37287_38e99227f8_0, local_t2p_l37288_3803d5a775_1, local_t2p_l37289_cdc21069ee_2, local_t2p_l37290_8d0502953c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37290_8d0502953c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("state_1485")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l37290_8d0502953c_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_6, value_7, value_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l37290_8d0502953c_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l37287_38e99227f8_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l37288_3803d5a775_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l37289_cdc21069ee_2.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_1e91cc601b85.fn_t2p_main__desktop_bindings_window_ts_t2p_222d657719(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _storage._copy_722c8d56560652(value_25, True)
                        value_27 = _Cell(value_26)
                        value_28 = capture1.get()
                        value_29 = _storage._copy_722c8d56560652(value_28, True)
                        value_30 = _Cell(value_29)
                        value_31 = capture2.get()
                        value_32 = _storage._copy_722c8d56560652(value_31, True)
                        value_33 = _Cell(value_32)
                        return value_24(value_27, value_30, value_33)
                    return _Function(unit_1e91cc601b85.fn_t2p_main__desktop_bindings_window_ts_t2p_222d657719, invoke, clone, state._function_code(unit_1e91cc601b85.fn_t2p_main__desktop_bindings_window_ts_t2p_222d657719), (state, capture0, capture1, capture2,))
                value_34 = _roots.keep(value_24(value_17, value_20, value_23))
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_35)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_0f1d7816b6 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_0f1d7816b6(state, local_t2p_l37312_1228a32973_0, local_t2p_l37313_784c4298c5_1, local_t2p_l37314_f56cbbf851_2, local_t2p_l37315_d35135092f_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_0f1d7816b6"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_0f1d7816b6, unit_2e76a4fa00f0, unit_a28d0c353178
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_0f1d7816b6:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_3 as unit_2e76a4fa00f0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_0f1d7816b6 = True
    with state._heap.frame(state, (local_t2p_l37312_1228a32973_0, local_t2p_l37313_784c4298c5_1, local_t2p_l37314_f56cbbf851_2, local_t2p_l37315_d35135092f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37315_d35135092f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l37315_d35135092f_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("@t2:async:1460:1462:parameterInput")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l37315_d35135092f_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l37312_1228a32973_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l37313_784c4298c5_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l37314_f56cbbf851_2.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_2e76a4fa00f0.fn_t2p_main__desktop_bindings_window_ts_t2p_5b3942eb26(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _storage._copy_722c8d56560652(value_25, True)
                        value_27 = _Cell(value_26)
                        value_28 = capture1.get()
                        value_29 = _storage._copy_722c8d56560652(value_28, True)
                        value_30 = _Cell(value_29)
                        value_31 = capture2.get()
                        value_32 = _storage._copy_722c8d56560652(value_31, True)
                        value_33 = _Cell(value_32)
                        return value_24(value_27, value_30, value_33)
                    return _Function(unit_2e76a4fa00f0.fn_t2p_main__desktop_bindings_window_ts_t2p_5b3942eb26, invoke, clone, state._function_code(unit_2e76a4fa00f0.fn_t2p_main__desktop_bindings_window_ts_t2p_5b3942eb26), (state, capture0, capture1, capture2,))
                value_34 = _roots.keep(value_24(value_17, value_20, value_23))
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_35)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts__in_1fe8e0c836 = False
def fn_t2p_main__desktop_bindings_window_ts__in_1fe8e0c836(state) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts__in_1fe8e0c836"
    global _linked_fn_t2p_main__desktop_bindings_window_ts__in_1fe8e0c836, unit_10ecf5643ac8, unit_55b411a462a0, unit_5f1acd6a945c, unit_c50c74c6b8ce, unit_e775cce15a84, unit_fa6768f26563
    if not _linked_fn_t2p_main__desktop_bindings_window_ts__in_1fe8e0c836:
        from harness._translated.units._desktop_bindings import window_e814f3d5ce as unit_10ecf5643ac8
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_f as unit_55b411a462a0
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_7 as unit_c50c74c6b8ce
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_e as unit_e775cce15a84
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main__desktop_bindings_window_ts__in_1fe8e0c836 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_t2p_main__desktop_bindings_window_ts_t2p_329036a157.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_c50c74c6b8ce.fn_t2p_main__desktop_bindings_window_ts_t2p_6b5cd7537e(state)
                    def clone():
                        return value_3()
                    return _Function(unit_c50c74c6b8ce.fn_t2p_main__desktop_bindings_window_ts_t2p_6b5cd7537e, invoke, clone, state._function_code(unit_c50c74c6b8ce.fn_t2p_main__desktop_bindings_window_ts_t2p_6b5cd7537e), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_55b411a462a0.fn_t2p_main__desktop_bindings_window_ts_t2p_15edfcdcf2(state)
                    def clone():
                        return value_6()
                    return _Function(unit_55b411a462a0.fn_t2p_main__desktop_bindings_window_ts_t2p_15edfcdcf2, invoke, clone, state._function_code(unit_55b411a462a0.fn_t2p_main__desktop_bindings_window_ts_t2p_15edfcdcf2), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_2, value_5, value_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = state.global_t2p_main__desktop_bindings_window_ts_t2p_329036a157.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_e775cce15a84.fn_t2p_main__desktop_bindings_window_ts_t2p_5bdcd921c0(state)
                    def clone():
                        return value_12()
                    return _Function(unit_e775cce15a84.fn_t2p_main__desktop_bindings_window_ts_t2p_5bdcd921c0, invoke, clone, state._function_code(unit_e775cce15a84.fn_t2p_main__desktop_bindings_window_ts_t2p_5bdcd921c0), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_c50c74c6b8ce.fn_t2p_main__desktop_bindings_window_ts_t2p_4f205697e1(state)
                    def clone():
                        return value_15()
                    return _Function(unit_c50c74c6b8ce.fn_t2p_main__desktop_bindings_window_ts_t2p_4f205697e1, invoke, clone, state._function_code(unit_c50c74c6b8ce.fn_t2p_main__desktop_bindings_window_ts_t2p_4f205697e1), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_11, value_14, value_17)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_38d9c19cee = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_38d9c19cee(state):
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_38d9c19cee"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_38d9c19cee, unit_fa6768f26563
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_38d9c19cee:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_38d9c19cee = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l72919_09045fa753_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l72919_09045fa753_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            except (_Return, _Thrown) as _stmt_error:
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
