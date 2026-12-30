# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_b95712830e = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_b95712830e(state, local_t2p_l37085_debbb4f0e6_0, local_t2p_l37086_46218aa190_1, local_t2p_l37087_6748a05b34_2) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_b95712830e"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_b95712830e, unit_55b411a462a0, unit_a28d0c353178
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_b95712830e:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_f as unit_55b411a462a0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_b95712830e = True
    with state._heap.frame(state, (local_t2p_l37085_debbb4f0e6_0, local_t2p_l37086_46218aa190_1, local_t2p_l37087_6748a05b34_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l37087_6748a05b34_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("_error_529")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("_error")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, value_6, value_7, value_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l37087_6748a05b34_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l37085_debbb4f0e6_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _storage._copy_722c8d56560652(value_12, False)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l37086_46218aa190_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17(capture0, capture1):
                    def invoke(argument2):
                        return unit_55b411a462a0.fn_t2p_main__desktop_bindings_window_ts_t2p_a19108d5c5(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _storage._copy_722c8d56560652(value_18, True)
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_17(value_20, value_22)
                    return _Function(unit_55b411a462a0.fn_t2p_main__desktop_bindings_window_ts_t2p_a19108d5c5, invoke, clone, state._function_code(unit_55b411a462a0.fn_t2p_main__desktop_bindings_window_ts_t2p_a19108d5c5), (state, capture0, capture1,))
                value_23 = _roots.keep(value_17(value_14, value_16))
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_24)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_85ceacd41f = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_85ceacd41f(state, local_t2p_l37114_900b2acf1a_0, local_t2p_l37115_b1898ba428_1, local_t2p_l37116_97d8825bf7_2) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_85ceacd41f"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_85ceacd41f, unit_1e91cc601b85, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e99ee3ce0b9d
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_85ceacd41f:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_5 as unit_1e91cc601b85
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_electron.runtime.units.runtime_source import electron_main_globals_fbd14a3b50 as unit_e99ee3ce0b9d
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_85ceacd41f = True
    with state._heap.frame(state, (local_t2p_l37114_900b2acf1a_0, local_t2p_l37115_b1898ba428_1, local_t2p_l37116_97d8825bf7_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l37116_97d8825bf7_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        _stmt_stack[-1].append(value_6)
                        local_t2p_l37117_7e8c8b9329_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l37117_7e8c8b9329_6)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = local_t2p_l37117_7e8c8b9329_6
                        value_9 = _storage._copy_722c8d56560652(value_8, False)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("eventName")
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l37116_97d8825bf7_2.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("eventName_293")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_10, value_11, value_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l37117_7e8c8b9329_6
                        value_19 = _storage._copy_722c8d56560652(value_18, False)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("attributes")
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l37116_97d8825bf7_2.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("attributes_307")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_20, value_21, value_26)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_28 = local_t2p_l37117_7e8c8b9329_6
                        value_29 = _storage._copy_722c8d56560652(value_28, False)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("timestamp")
                        _stmt_stack[-1].append(value_31)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_32 = _Cell("Date")
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(True)
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_e99ee3ce0b9d.fn_t2p_rt_electron_main_globals_ts_jsElectr_cd6b28a843(state, value_32, value_33)
                                _stmt_stack[-1].append(value_34)
                                local_t2p_l37118_213ee0adfe_34 = value_34
                                _roots.scopes[-1].append(local_t2p_l37118_213ee0adfe_34)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_36 = local_t2p_l37118_213ee0adfe_34
                                value_37 = _storage._copy_722c8d56560652(value_36, False)
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = "now"
                                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_38, value_41)
                                _stmt_stack[-1].append(value_42)
                                local_t2p_l37119_04b488f1af_42 = value_42
                                _roots.scopes[-1].append(local_t2p_l37119_04b488f1af_42)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_44 = local_t2p_l37118_213ee0adfe_34
                                value_45 = _storage._copy_722c8d56560652(value_44, False)
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = local_t2p_l37119_04b488f1af_42
                                value_48 = _storage._copy_722c8d56560652(value_47, False)
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_46, value_49)
                                _stmt_stack[-1].append(value_50)
                                local_t2p_l37120_d6db2805c8_50 = value_50
                                _roots.scopes[-1].append(local_t2p_l37120_d6db2805c8_50)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_52 = local_t2p_l37120_d6db2805c8_50
                            value_53 = _storage._copy_722c8d56560652(value_52, False)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l37118_213ee0adfe_34
                            value_56 = _storage._copy_722c8d56560652(value_55, False)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = local_t2p_l37119_04b488f1af_42
                            value_59 = _storage._copy_722c8d56560652(value_58, False)
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            with _roots.heap.scope_context:
                                try:
                                    value_61 = _Vector([], 0)
                                    local_t2p_l37121_d99cdf0ffb_61 = _roots.bind(_Cell(value_61))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_63 = _roots.keep(local_t2p_l37121_d99cdf0ffb_61)
                                value_64 = value_63
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_54, value_57, value_60, value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = value_66
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_30, value_31, value_68)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_70 = local_t2p_l37117_7e8c8b9329_6
                    value_71 = _storage._copy_722c8d56560652(value_70, False)
                    _stmt_stack[-1].append(value_71)
                    value_72 = value_71
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_73)
            except (_Return, _Thrown) as _stmt_error:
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
                value_75 = local_t2p_l37116_97d8825bf7_2.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l37114_900b2acf1a_0.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _storage._copy_722c8d56560652(value_77, False)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l37115_b1898ba428_1.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                def value_82(capture0, capture1):
                    def invoke(argument2):
                        return unit_1e91cc601b85.fn_t2p_main__desktop_bindings_window_ts_t2p_659586f034(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_83 = capture0.get()
                        value_84 = _storage._copy_722c8d56560652(value_83, True)
                        value_85 = _Cell(value_84)
                        value_86 = capture1.get()
                        value_87 = _Cell(value_86)
                        return value_82(value_85, value_87)
                    return _Function(unit_1e91cc601b85.fn_t2p_main__desktop_bindings_window_ts_t2p_659586f034, invoke, clone, state._function_code(unit_1e91cc601b85.fn_t2p_main__desktop_bindings_window_ts_t2p_659586f034), (state, capture0, capture1,))
                value_88 = _roots.keep(value_82(value_79, value_81))
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_76, value_89)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_251631ffcd = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_251631ffcd(state, local_t2p_l37235_00f7cf73ad_0, local_t2p_l37236_180be9ee25_1) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_251631ffcd"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_251631ffcd, unit_253d8bd39d4a, unit_a28d0c353178
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_251631ffcd:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_1 as unit_253d8bd39d4a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_251631ffcd = True
    with state._heap.frame(state, (local_t2p_l37235_00f7cf73ad_0, local_t2p_l37236_180be9ee25_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l37236_180be9ee25_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l37235_00f7cf73ad_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8(capture0):
                    def invoke(argument1):
                        return unit_253d8bd39d4a.fn_t2p_main__desktop_bindings_window_ts_t2p_22e1f4a722(state, capture0, _Cell(argument1))
                    def clone():
                        value_9 = capture0.get()
                        value_10 = _storage._copy_722c8d56560652(value_9, True)
                        value_11 = _Cell(value_10)
                        return value_8(value_11)
                    return _Function(unit_253d8bd39d4a.fn_t2p_main__desktop_bindings_window_ts_t2p_22e1f4a722, invoke, clone, state._function_code(unit_253d8bd39d4a.fn_t2p_main__desktop_bindings_window_ts_t2p_22e1f4a722), (state, capture0,))
                value_12 = _roots.keep(value_8(value_7))
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_13)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_fd4716dfc5 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_fd4716dfc5(state, local_t2p_l37239_0ded2ea1dc_0, local_t2p_l37240_b8f0f33d3e_1) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_fd4716dfc5"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_fd4716dfc5, unit_a28d0c353178, unit_c50c74c6b8ce
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_fd4716dfc5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_7 as unit_c50c74c6b8ce
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_fd4716dfc5 = True
    with state._heap.frame(state, (local_t2p_l37239_0ded2ea1dc_0, local_t2p_l37240_b8f0f33d3e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l37240_b8f0f33d3e_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l37240_b8f0f33d3e_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:1258:1260:parameterInput")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l37240_b8f0f33d3e_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l37239_0ded2ea1dc_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16(capture0):
                    def invoke(argument1):
                        return unit_c50c74c6b8ce.fn_t2p_main__desktop_bindings_window_ts_t2p_4ac77cfebb(state, capture0, _Cell(argument1))
                    def clone():
                        value_17 = capture0.get()
                        value_18 = _storage._copy_722c8d56560652(value_17, True)
                        value_19 = _Cell(value_18)
                        return value_16(value_19)
                    return _Function(unit_c50c74c6b8ce.fn_t2p_main__desktop_bindings_window_ts_t2p_4ac77cfebb, invoke, clone, state._function_code(unit_c50c74c6b8ce.fn_t2p_main__desktop_bindings_window_ts_t2p_4ac77cfebb), (state, capture0,))
                value_20 = _roots.keep(value_16(value_15))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_21)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_fd60e0f6a3 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_fd60e0f6a3(state, local_t2p_l37295_a2e82ec86d_0, local_t2p_l37296_7564124163_1, local_t2p_l37297_ebbcd79756_2, local_t2p_l37298_d25b4bc730_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_fd60e0f6a3"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_fd60e0f6a3, unit_349e32780bd5, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_fd60e0f6a3:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_4 as unit_349e32780bd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_fd60e0f6a3 = True
    with state._heap.frame(state, (local_t2p_l37295_a2e82ec86d_0, local_t2p_l37296_7564124163_1, local_t2p_l37297_ebbcd79756_2, local_t2p_l37298_d25b4bc730_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37298_d25b4bc730_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l37295_a2e82ec86d_0.get()
                        value_8 = _storage._copy_722c8d56560652(value_7, False)
                        local_t2p_l37299_6946b3020b_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l37299_6946b3020b_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = local_t2p_l37299_6946b3020b_8
                    value_11 = _storage._read_tag_722c8d56560652(value_10, _roots.operands[-1])
                    value_12 = value_11 == 0
                    value_13 = value_12
                    if not value_12:
                        value_14 = local_t2p_l37299_6946b3020b_8
                        value_15 = _storage._read_tag_722c8d56560652(value_14, _roots.operands[-1])
                        value_16 = value_15 == 1
                        value_13 = value_16
                    if value_13:
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_18)
                        value_17 = value_18
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l37299_6946b3020b_8
                                value_20 = _storage._copy_722c8d56560652(value_19, False)
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell("account")
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, value_22)
                                _stmt_stack[-1].append(value_23)
                                local_t2p_l37300_00d0f1a6de_23 = value_23
                                _roots.scopes[-1].append(local_t2p_l37300_00d0f1a6de_23)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_25 = local_t2p_l37300_00d0f1a6de_23
                                value_26 = _storage._copy_722c8d56560652(value_25, False)
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = "state"
                                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_27, value_30)
                                _stmt_stack[-1].append(value_31)
                                local_t2p_l37301_385648260f_31 = value_31
                                _roots.scopes[-1].append(local_t2p_l37301_385648260f_31)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_33 = local_t2p_l37300_00d0f1a6de_23
                                value_34 = _storage._copy_722c8d56560652(value_33, False)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l37301_385648260f_31
                                value_37 = _storage._copy_722c8d56560652(value_36, False)
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_35, value_38)
                                _stmt_stack[-1].append(value_39)
                                local_t2p_l37302_cf4b879e43_39 = value_39
                                _roots.scopes[-1].append(local_t2p_l37302_cf4b879e43_39)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_41 = local_t2p_l37302_cf4b879e43_39
                            value_42 = _storage._copy_722c8d56560652(value_41, False)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = local_t2p_l37300_00d0f1a6de_23
                            value_45 = _storage._copy_722c8d56560652(value_44, False)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = local_t2p_l37301_385648260f_31
                            value_48 = _storage._copy_722c8d56560652(value_47, False)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            with _roots.heap.scope_context:
                                try:
                                    value_50 = _Vector([], 0)
                                    local_t2p_l37303_c459384c57_50 = _roots.bind(_Cell(value_50))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_52 = _roots.keep(local_t2p_l37303_c459384c57_50)
                                value_53 = value_52
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_43, value_46, value_49, value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = value_55
                        value_17 = value_56
                    value_57 = _roots.keep(value_17)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_58)
            except (_Return, _Thrown) as _stmt_error:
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
                value_60 = local_t2p_l37298_d25b4bc730_3.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l37295_a2e82ec86d_0.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _storage._copy_722c8d56560652(value_62, False)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l37296_7564124163_1.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _storage._copy_722c8d56560652(value_65, False)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l37297_ebbcd79756_2.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _storage._copy_722c8d56560652(value_68, False)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                def value_71(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_349e32780bd5.fn_t2p_main__desktop_bindings_window_ts_t2p_f2f0963b0c(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_72 = capture0.get()
                        value_73 = _storage._copy_722c8d56560652(value_72, True)
                        value_74 = _Cell(value_73)
                        value_75 = capture1.get()
                        value_76 = _storage._copy_722c8d56560652(value_75, True)
                        value_77 = _Cell(value_76)
                        value_78 = capture2.get()
                        value_79 = _storage._copy_722c8d56560652(value_78, True)
                        value_80 = _Cell(value_79)
                        return value_71(value_74, value_77, value_80)
                    return _Function(unit_349e32780bd5.fn_t2p_main__desktop_bindings_window_ts_t2p_f2f0963b0c, invoke, clone, state._function_code(unit_349e32780bd5.fn_t2p_main__desktop_bindings_window_ts_t2p_f2f0963b0c), (state, capture0, capture1, capture2,))
                value_81 = _roots.keep(value_71(value_64, value_67, value_70))
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_61, value_82)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_f320b0301e = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_f320b0301e(state, local_t2p_l37323_5b8e87a6ae_0, local_t2p_l37324_d0c0477f03_1, local_t2p_l37325_dfdafaa885_2, local_t2p_l37326_82284246ce_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_f320b0301e"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_f320b0301e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_f320b0301e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_f320b0301e = True
    with state._heap.frame(state, (local_t2p_l37323_5b8e87a6ae_0, local_t2p_l37324_d0c0477f03_1, local_t2p_l37325_dfdafaa885_2, local_t2p_l37326_82284246ce_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37326_82284246ce_3.get()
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_8b3eb4700a = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_8b3eb4700a(state, local_t2p_l37403_c6cc0f96a9_0, local_t2p_l37404_c5814de2aa_1, local_t2p_l37405_4a3a117236_2, local_t2p_l37406_5f8a67f8f8_3) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_8b3eb4700a"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_8b3eb4700a, unit_a28d0c353178, unit_a3874a32cfb8
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_8b3eb4700a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_c as unit_a3874a32cfb8
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_8b3eb4700a = True
    with state._heap.frame(state, (local_t2p_l37403_c6cc0f96a9_0, local_t2p_l37404_c5814de2aa_1, local_t2p_l37405_4a3a117236_2, local_t2p_l37406_5f8a67f8f8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l37406_5f8a67f8f8_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l37406_5f8a67f8f8_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("@t2:async:1869:1875:parameterInput")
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
                value_13 = local_t2p_l37406_5f8a67f8f8_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l37403_c6cc0f96a9_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _storage._copy_722c8d56560652(value_15, False)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l37404_c5814de2aa_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l37405_4a3a117236_2.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _storage._copy_722c8d56560652(value_21, False)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_a3874a32cfb8.fn_t2p_main__desktop_bindings_window_ts_t2p_b25343e8b4(state, capture0, capture1, capture2, _Cell(argument3))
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
                    return _Function(unit_a3874a32cfb8.fn_t2p_main__desktop_bindings_window_ts_t2p_b25343e8b4, invoke, clone, state._function_code(unit_a3874a32cfb8.fn_t2p_main__desktop_bindings_window_ts_t2p_b25343e8b4), (state, capture0, capture1, capture2,))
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

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_9de3b30d27 = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_9de3b30d27(state):
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_9de3b30d27"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_9de3b30d27, unit_10ecf5643ac8
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_9de3b30d27:
        from harness._translated.units._desktop_bindings import window_e814f3d5ce as unit_10ecf5643ac8
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_9de3b30d27 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_main__desktop_bindings_window_ts_t2p_329036a157.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_main__desktop_bindings_window_ts_t2p_d6ba3ba48f = False
def fn_t2p_main__desktop_bindings_window_ts_t2p_d6ba3ba48f(state) -> None:
    "Generated function: fn_t2p_main__desktop_bindings_window_ts_t2p_d6ba3ba48f"
    global _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_d6ba3ba48f, unit_c50c74c6b8ce
    if not _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_d6ba3ba48f:
        from harness._translated.units._desktop_bindings.window_e814f3d5ce.functions import part_7 as unit_c50c74c6b8ce
        _linked_fn_t2p_main__desktop_bindings_window_ts_t2p_d6ba3ba48f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_c50c74c6b8ce.fn_t2p_main__desktop_bindings_window_ts__in_3b77a18b07(state)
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
