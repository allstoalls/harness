# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_isolate_ts_t2p__0578431d44 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__0578431d44(state, local_t2p_l228_6a7fb1bc94_0, local_t2p_l229_5aaa784563_1, local_t2p_l230_8e22a7c75d_2, local_t2p_l231_a364d5672e_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__0578431d44"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0578431d44, unit_22d61b347086, unit_978244ecfe9e, unit_a28d0c353178, unit_ea9546d6fc02
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0578431d44:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_f as unit_22d61b347086
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0578431d44 = True
    with state._heap.frame(state, (local_t2p_l228_6a7fb1bc94_0, local_t2p_l229_5aaa784563_1, local_t2p_l230_8e22a7c75d_2, local_t2p_l231_a364d5672e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l231_a364d5672e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_8)
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l231_a364d5672e_3.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l228_6a7fb1bc94_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l229_5aaa784563_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l230_8e22a7c75d_2.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        def value_18(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__7482f8e133(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_19 = capture0.get()
                                value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                                value_21 = _Cell(value_20)
                                value_22 = capture1.get()
                                value_23 = _Cell(value_22)
                                value_24 = capture2.get()
                                value_25 = _Cell(value_24)
                                return value_18(value_21, value_23, value_25)
                            return _Function(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__7482f8e133, invoke, clone, state._function_code(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__7482f8e133), (state, capture0, capture1, capture2,))
                        value_26 = _roots.keep(value_18(value_13, value_15, value_17))
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_27)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_29 = local_t2p_l231_a364d5672e_3.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l228_6a7fb1bc94_0.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l229_5aaa784563_1.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l230_8e22a7c75d_2.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        def value_37(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__c950503493(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_38 = capture0.get()
                                value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                                value_40 = _Cell(value_39)
                                value_41 = capture1.get()
                                value_42 = _Cell(value_41)
                                value_43 = capture2.get()
                                value_44 = _Cell(value_43)
                                return value_37(value_40, value_42, value_44)
                            return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__c950503493, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__c950503493), (state, capture0, capture1, capture2,))
                        value_45 = _roots.keep(value_37(value_32, value_34, value_36))
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_46)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__0f7b96fd00 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__0f7b96fd00(state, local_t2p_l232_30d45adcf1_0, local_t2p_l233_e0ea624ee3_1, local_t2p_l234_99f8724dff_2, local_t2p_l235_26c22d455c_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__0f7b96fd00"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0f7b96fd00, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0f7b96fd00:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__0f7b96fd00 = True
    with state._heap.frame(state, (local_t2p_l232_30d45adcf1_0, local_t2p_l233_e0ea624ee3_1, local_t2p_l234_99f8724dff_2, local_t2p_l235_26c22d455c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l235_26c22d455c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_7 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell(True)
                                _stmt_stack[-1].append(value_8)
                                value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_7, value_8)
                                _stmt_stack[-1].append(value_9)
                                local_t2p_l236_fe30b3e5b5_9 = value_9
                                _roots.scopes[-1].append(local_t2p_l236_fe30b3e5b5_9)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_11 = local_t2p_l236_fe30b3e5b5_9
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = "ownKeys"
                                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l237_c486ecb3d7_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l237_c486ecb3d7_16)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_18 = local_t2p_l236_fe30b3e5b5_9
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l237_c486ecb3d7_16
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l238_82cc8a8f4f_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l238_82cc8a8f4f_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = local_t2p_l238_82cc8a8f4f_22
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l236_fe30b3e5b5_9
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l237_c486ecb3d7_16
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_30 = local_t2p_l235_26c22d455c_3.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell("newMap_2668")
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_31, value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _roots.keep(_Vector([value_34], 1))
                                    local_t2p_l239_4a1fc9c484_35 = _roots.bind(_Cell(value_35))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_37 = _roots.keep(local_t2p_l239_4a1fc9c484_35)
                                value_38 = value_37
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = value_40
                        local_t2p_l240_b2de68daa3_41 = value_41
                        _roots.scopes[-1].append(local_t2p_l240_b2de68daa3_41)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_43 = local_t2p_l240_b2de68daa3_41
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = "includes"
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_44, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l241_ea025e53d8_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l241_ea025e53d8_48)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_50 = local_t2p_l240_b2de68daa3_41
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l241_ea025e53d8_48
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_51, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l242_b6edf2537f_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l242_b6edf2537f_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_56 = local_t2p_l242_b6edf2537f_54
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = local_t2p_l240_b2de68daa3_41
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = local_t2p_l241_ea025e53d8_48
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_62 = local_t2p_l235_26c22d455c_3.get()
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell("name_4885")
                            _stmt_stack[-1].append(value_64)
                            value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_63, value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _roots.keep(_Vector([value_68], 1))
                            local_t2p_l243_ca8ea9adc4_69 = _roots.bind(_Cell(value_69))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_71 = _roots.keep(local_t2p_l243_ca8ea9adc4_69)
                        value_72 = value_71
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_57, value_59, value_61, value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = value_74
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_76)
                value_78 = not (value_77)
                value_79 = value_78
                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_79,))
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_81)
            except (_Return, _Thrown) as _stmt_error:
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
                value_83 = local_t2p_l235_26c22d455c_3.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l232_30d45adcf1_0.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l233_e0ea624ee3_1.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l234_99f8724dff_2.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                def value_91(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_vendor_loader_src_config_isolate_ts_t2p__0578431d44(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_92 = capture0.get()
                        value_93 = _storage._copy_e18b50ad06c684(value_92, True)
                        value_94 = _Cell(value_93)
                        value_95 = capture1.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture2.get()
                        value_98 = _Cell(value_97)
                        return value_91(value_94, value_96, value_98)
                    return _Function(fn_vendor_loader_src_config_isolate_ts_t2p__0578431d44, invoke, clone, state._function_code(fn_vendor_loader_src_config_isolate_ts_t2p__0578431d44), (state, capture0, capture1, capture2,))
                value_99 = _roots.keep(value_91(value_86, value_88, value_90))
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_84, value_100)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__4fd6b405e0 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__4fd6b405e0(state, local_t2p_l276_55f02fefb6_0, local_t2p_l277_0aa4415d08_1, local_t2p_l278_ed361bf816_2, local_t2p_l279_6d31a1df08_3, local_t2p_l280_ccb2842d97_4, local_t2p_l281_864fd093f5_5, local_t2p_l282_eccd916f33_6):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__4fd6b405e0"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__4fd6b405e0, unit_232313f05355, unit_5f1acd6a945c, unit_8708833b1cd3, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__4fd6b405e0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__4fd6b405e0 = True
    with state._heap.frame(state, (local_t2p_l276_55f02fefb6_0, local_t2p_l277_0aa4415d08_1, local_t2p_l278_ed361bf816_2, local_t2p_l279_6d31a1df08_3, local_t2p_l280_ccb2842d97_4, local_t2p_l281_864fd093f5_5, local_t2p_l282_eccd916f33_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("symbol1")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l283_a60f7df81f_10 = value_10
                _roots.scopes[-1].append(local_t2p_l283_a60f7df81f_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = _Cell("symbol2")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l284_dfa7d30a39_14 = value_14
                _roots.scopes[-1].append(local_t2p_l284_dfa7d30a39_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = _Cell("flag1")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l285_2425caa580_18 = value_18
                _roots.scopes[-1].append(local_t2p_l285_2425caa580_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = _Cell("flag2")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l286_8dc26dbca8_22 = value_22
                _roots.scopes[-1].append(local_t2p_l286_8dc26dbca8_22)
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = _Cell("symbol3")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l287_01dde00aec_26 = value_26
                _roots.scopes[-1].append(local_t2p_l287_01dde00aec_26)
            except (_Return, _Thrown) as _stmt_error:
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
                value_28 = _Cell("flag3")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l288_8122bdc4d3_30 = value_30
                _roots.scopes[-1].append(local_t2p_l288_8122bdc4d3_30)
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l277_0aa4415d08_1.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l282_eccd916f33_6.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_35, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayOf_396999____4efb32e275(state, value_39)
                _stmt_stack[-1].append(value_40)
                local_t2p_l289_4cb4af9464_40 = _roots.bind(_Cell(value_40))
            except (_Return, _Thrown) as _stmt_error:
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
                value_42 = local_t2p_l283_a60f7df81f_10
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l290_3751000242_43 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_45 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_47 = local_t2p_l289_4cb4af9464_40.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_48, value_49)
                                    _stmt_stack[-1].append(value_50)
                                    local_t2p_l290_3751000242_43.value = value_50
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_46:
                                if value_46.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l291_5809a249c8_50 = _roots.bind(_Cell(value_46.value))
                                        with _roots.heap.statement_context:
                                            value_52 = None
                                            try:
                                                try:
                                                    def value_54():
                                                        with _roots.heap.statement_context:
                                                            value_55 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_57 = local_t2p_l289_4cb4af9464_40.get()
                                                                        _stmt_stack[-1].append(value_57)
                                                                        value_58 = _Cell(value_57)
                                                                        _stmt_stack[-1].append(value_58)
                                                                        value_59 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_58)
                                                                except _Thrown as value_56:
                                                                    if value_56.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l292_88a9b18506_59 = _roots.bind(_Cell(value_56.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_56:
                                                                value_55 = value_56
                                                            if not isinstance(value_55, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_55):
                                                                        pass
                                                                except BaseException as value_56:
                                                                    value_55 = value_56
                                                            if value_55 is not None:
                                                                raise value_55
                                                    value_54()
                                                except _Thrown as value_53:
                                                    if value_53.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l293_f687b2b006_60 = _roots.bind(_Cell(value_53.value))
                                                    else:
                                                        raise
                                            except BaseException as value_53:
                                                value_52 = value_53
                                            if not isinstance(value_52, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_52):
                                                        pass
                                                except BaseException as value_53:
                                                    value_52 = value_53
                                            if value_52 is not None:
                                                raise value_52
                                        _stmt_stack.append([])
                                        try:
                                            value_62 = local_t2p_l291_5809a249c8_50.get()
                                            _stmt_stack[-1].append(value_62)
                                            raise _Thrown("_exception_e18b50ad06c684", value_62, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_46:
                            value_45 = value_46
                        if not isinstance(value_45, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_45):
                                    pass
                            except BaseException as value_46:
                                value_45 = value_46
                        if value_45 is not None:
                            raise value_45
                    value_63 = local_t2p_l290_3751000242_43.get()
                    _stmt_stack[-1].append(value_63)
                    value_64 = value_63
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_43, value_65)
            with _roots.heap.statement_context:
                value_67 = local_t2p_l284_dfa7d30a39_14
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l294_45012bf809_68 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_70 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_72 = local_t2p_l289_4cb4af9464_40.get()
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_73, value_74)
                                    _stmt_stack[-1].append(value_75)
                                    local_t2p_l294_45012bf809_68.value = value_75
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_71:
                                if value_71.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l295_2000fa4f39_75 = _roots.bind(_Cell(value_71.value))
                                        with _roots.heap.statement_context:
                                            value_77 = None
                                            try:
                                                try:
                                                    def value_79():
                                                        with _roots.heap.statement_context:
                                                            value_80 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_82 = local_t2p_l289_4cb4af9464_40.get()
                                                                        _stmt_stack[-1].append(value_82)
                                                                        value_83 = _Cell(value_82)
                                                                        _stmt_stack[-1].append(value_83)
                                                                        value_84 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_83)
                                                                except _Thrown as value_81:
                                                                    if value_81.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l296_e9b6d1fa5b_84 = _roots.bind(_Cell(value_81.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_81:
                                                                value_80 = value_81
                                                            if not isinstance(value_80, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_80):
                                                                        pass
                                                                except BaseException as value_81:
                                                                    value_80 = value_81
                                                            if value_80 is not None:
                                                                raise value_80
                                                    value_79()
                                                except _Thrown as value_78:
                                                    if value_78.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l297_2848b409cc_85 = _roots.bind(_Cell(value_78.value))
                                                    else:
                                                        raise
                                            except BaseException as value_78:
                                                value_77 = value_78
                                            if not isinstance(value_77, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_77):
                                                        pass
                                                except BaseException as value_78:
                                                    value_77 = value_78
                                            if value_77 is not None:
                                                raise value_77
                                        _stmt_stack.append([])
                                        try:
                                            value_87 = local_t2p_l295_2000fa4f39_75.get()
                                            _stmt_stack[-1].append(value_87)
                                            raise _Thrown("_exception_e18b50ad06c684", value_87, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_71:
                            value_70 = value_71
                        if not isinstance(value_70, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_70):
                                    pass
                            except BaseException as value_71:
                                value_70 = value_71
                        if value_70 is not None:
                            raise value_70
                    value_88 = local_t2p_l294_45012bf809_68.get()
                    _stmt_stack[-1].append(value_88)
                    value_89 = value_88
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_68, value_90)
            with _roots.heap.statement_context:
                value_92 = local_t2p_l285_2425caa580_18
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l298_485020c907_93 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_95 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_97 = local_t2p_l289_4cb4af9464_40.get()
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_98, value_99)
                                    _stmt_stack[-1].append(value_100)
                                    local_t2p_l298_485020c907_93.value = value_100
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_96:
                                if value_96.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l299_75376850f1_100 = _roots.bind(_Cell(value_96.value))
                                        with _roots.heap.statement_context:
                                            value_102 = None
                                            try:
                                                try:
                                                    def value_104():
                                                        with _roots.heap.statement_context:
                                                            value_105 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_107 = local_t2p_l289_4cb4af9464_40.get()
                                                                        _stmt_stack[-1].append(value_107)
                                                                        value_108 = _Cell(value_107)
                                                                        _stmt_stack[-1].append(value_108)
                                                                        value_109 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_108)
                                                                except _Thrown as value_106:
                                                                    if value_106.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l300_5837fcac6d_109 = _roots.bind(_Cell(value_106.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_106:
                                                                value_105 = value_106
                                                            if not isinstance(value_105, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_105):
                                                                        pass
                                                                except BaseException as value_106:
                                                                    value_105 = value_106
                                                            if value_105 is not None:
                                                                raise value_105
                                                    value_104()
                                                except _Thrown as value_103:
                                                    if value_103.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l301_ffbfeb1fe0_110 = _roots.bind(_Cell(value_103.value))
                                                    else:
                                                        raise
                                            except BaseException as value_103:
                                                value_102 = value_103
                                            if not isinstance(value_102, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_102):
                                                        pass
                                                except BaseException as value_103:
                                                    value_102 = value_103
                                            if value_102 is not None:
                                                raise value_102
                                        _stmt_stack.append([])
                                        try:
                                            value_112 = local_t2p_l299_75376850f1_100.get()
                                            _stmt_stack[-1].append(value_112)
                                            raise _Thrown("_exception_e18b50ad06c684", value_112, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_96:
                            value_95 = value_96
                        if not isinstance(value_95, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_95):
                                    pass
                            except BaseException as value_96:
                                value_95 = value_96
                        if value_95 is not None:
                            raise value_95
                    value_113 = local_t2p_l298_485020c907_93.get()
                    _stmt_stack[-1].append(value_113)
                    value_114 = value_113
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_93, value_115)
            with _roots.heap.statement_context:
                value_117 = local_t2p_l286_8dc26dbca8_22
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l302_10e8864d93_118 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_120 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_122 = local_t2p_l289_4cb4af9464_40.get()
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(3.0)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_123, value_124)
                                    _stmt_stack[-1].append(value_125)
                                    local_t2p_l302_10e8864d93_118.value = value_125
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_121:
                                if value_121.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l303_3e82642130_125 = _roots.bind(_Cell(value_121.value))
                                        with _roots.heap.statement_context:
                                            value_127 = None
                                            try:
                                                try:
                                                    def value_129():
                                                        with _roots.heap.statement_context:
                                                            value_130 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_132 = local_t2p_l289_4cb4af9464_40.get()
                                                                        _stmt_stack[-1].append(value_132)
                                                                        value_133 = _Cell(value_132)
                                                                        _stmt_stack[-1].append(value_133)
                                                                        value_134 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_133)
                                                                except _Thrown as value_131:
                                                                    if value_131.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l304_f7bf752b09_134 = _roots.bind(_Cell(value_131.value))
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
                                                    value_129()
                                                except _Thrown as value_128:
                                                    if value_128.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l305_b60955803d_135 = _roots.bind(_Cell(value_128.value))
                                                    else:
                                                        raise
                                            except BaseException as value_128:
                                                value_127 = value_128
                                            if not isinstance(value_127, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_127):
                                                        pass
                                                except BaseException as value_128:
                                                    value_127 = value_128
                                            if value_127 is not None:
                                                raise value_127
                                        _stmt_stack.append([])
                                        try:
                                            value_137 = local_t2p_l303_3e82642130_125.get()
                                            _stmt_stack[-1].append(value_137)
                                            raise _Thrown("_exception_e18b50ad06c684", value_137, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_121:
                            value_120 = value_121
                        if not isinstance(value_120, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_120):
                                    pass
                            except BaseException as value_121:
                                value_120 = value_121
                        if value_120 is not None:
                            raise value_120
                    value_138 = local_t2p_l302_10e8864d93_118.get()
                    _stmt_stack[-1].append(value_138)
                    value_139 = value_138
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_118, value_140)
            _stmt_stack.append([])
            try:
                value_142 = local_t2p_l289_4cb4af9464_40.get()
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(4.0)
                _stmt_stack[-1].append(value_144)
                value_145 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsDestructureFinish_39875_9482055e31(state, value_143, value_144)
            except (_Return, _Thrown) as _stmt_error:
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
                value_146 = local_t2p_l287_01dde00aec_26
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = local_t2p_l281_864fd093f5_5.get()
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664.get()
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell("Context")
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell("Context")
                _stmt_stack[-1].append(value_153)
                value_154 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_151, value_152, value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell("isolate")
                _stmt_stack[-1].append(value_156)
                value_157 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_155, value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_149, value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = local_t2p_l282_eccd916f33_6.get()
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_160, value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_147, value_164)
            except (_Return, _Thrown) as _stmt_error:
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
                value_166 = local_t2p_l288_8122bdc4d3_30
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = local_t2p_l281_864fd093f5_5.get()
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = local_t2p_l276_55f02fefb6_0.get()
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = local_t2p_l282_eccd916f33_6.get()
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_173, value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_169, value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_167, value_179)
            except (_Return, _Thrown) as _stmt_error:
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
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_181 = local_t2p_l283_a60f7df81f_10
                                value_182 = _Cell(value_181)
                                _stmt_stack[-1].append(value_182)
                                value_183 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_182)
                                _stmt_stack[-1].append(value_183)
                                value_184 = _Cell(value_183)
                                _stmt_stack[-1].append(value_184)
                                value_185 = local_t2p_l287_01dde00aec_26
                                value_186 = _Cell(value_185)
                                _stmt_stack[-1].append(value_186)
                                value_187 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_186)
                                _stmt_stack[-1].append(value_187)
                                value_188 = _Cell(value_187)
                                _stmt_stack[-1].append(value_188)
                                value_189 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_184, value_188)
                                value_190 = value_189
                                value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_190,))
                                _stmt_stack[-1].append(value_191)
                                local_t2p_l306_e215249c92_191 = value_191
                                _roots.scopes[-1].append(local_t2p_l306_e215249c92_191)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_193 = local_t2p_l306_e215249c92_191
                            value_194 = _Cell(value_193)
                            _stmt_stack[-1].append(value_194)
                            value_195 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_194)
                            if value_195:
                                value_197 = local_t2p_l306_e215249c92_191
                                value_196 = value_197
                            else:
                                value_198 = local_t2p_l284_dfa7d30a39_14
                                value_199 = _Cell(value_198)
                                _stmt_stack[-1].append(value_199)
                                value_200 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_199)
                                _stmt_stack[-1].append(value_200)
                                value_201 = _Cell(value_200)
                                _stmt_stack[-1].append(value_201)
                                value_202 = local_t2p_l287_01dde00aec_26
                                value_203 = _Cell(value_202)
                                _stmt_stack[-1].append(value_203)
                                value_204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_203)
                                _stmt_stack[-1].append(value_204)
                                value_205 = _Cell(value_204)
                                _stmt_stack[-1].append(value_205)
                                value_206 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_201, value_205)
                                value_207 = value_206
                                value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_207,))
                                _stmt_stack[-1].append(value_208)
                                value_196 = value_208
                            value_209 = _roots.keep(value_196)
                        local_t2p_l307_165bfd6498_209 = value_209
                        _roots.scopes[-1].append(local_t2p_l307_165bfd6498_209)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_211 = local_t2p_l307_165bfd6498_209
                    value_212 = _Cell(value_211)
                    _stmt_stack[-1].append(value_212)
                    value_213 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_212)
                    if value_213:
                        value_215 = local_t2p_l285_2425caa580_18
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = _Cell(value_217)
                        _stmt_stack[-1].append(value_218)
                        value_219 = local_t2p_l288_8122bdc4d3_30
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        value_221 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_220)
                        _stmt_stack[-1].append(value_221)
                        value_222 = _Cell(value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_218, value_222)
                        value_224 = value_223
                        value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_224,))
                        _stmt_stack[-1].append(value_225)
                        value_226 = _Cell(value_225)
                        _stmt_stack[-1].append(value_226)
                        value_227 = local_t2p_l285_2425caa580_18
                        value_228 = _Cell(value_227)
                        _stmt_stack[-1].append(value_228)
                        value_229 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_228)
                        _stmt_stack[-1].append(value_229)
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        value_231 = local_t2p_l286_8dc26dbca8_22
                        value_232 = _Cell(value_231)
                        _stmt_stack[-1].append(value_232)
                        value_233 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_232)
                        _stmt_stack[-1].append(value_233)
                        value_234 = _Cell(value_233)
                        _stmt_stack[-1].append(value_234)
                        value_235 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_230, value_234)
                        value_236 = value_235
                        value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_236,))
                        _stmt_stack[-1].append(value_237)
                        value_238 = _Cell(value_237)
                        _stmt_stack[-1].append(value_238)
                        value_239 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_226, value_238)
                        value_240 = not (value_239)
                        value_241 = value_240
                        value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_241,))
                        _stmt_stack[-1].append(value_242)
                        value_214 = value_242
                    else:
                        value_243 = local_t2p_l307_165bfd6498_209
                        value_214 = value_243
                    value_244 = _roots.keep(value_214)
                raise _Return(value_244)
            except (_Return, _Thrown) as _stmt_error:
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
                value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_245)
                raise _Return(value_245)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__90dfa3c003 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__90dfa3c003(state, local_t2p_l421_8683cd7679_0, local_t2p_l422_e0d8907585_1, local_t2p_l423_fc274b76e1_2, local_t2p_l424_7b20a309d4_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__90dfa3c003"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__90dfa3c003, unit_a28d0c353178, unit_b9779561961f
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__90dfa3c003:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_d as unit_b9779561961f
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__90dfa3c003 = True
    with state._heap.frame(state, (local_t2p_l421_8683cd7679_0, local_t2p_l422_e0d8907585_1, local_t2p_l423_fc274b76e1_2, local_t2p_l424_7b20a309d4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l424_7b20a309d4_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l424_7b20a309d4_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_6, value_10, value_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l424_7b20a309d4_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l421_8683cd7679_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l422_e0d8907585_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l423_fc274b76e1_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__43e5fbe7b7(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                        value_24 = _Cell(value_23)
                        value_25 = capture1.get()
                        value_26 = _Cell(value_25)
                        value_27 = capture2.get()
                        value_28 = _Cell(value_27)
                        return value_21(value_24, value_26, value_28)
                    return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__43e5fbe7b7, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__43e5fbe7b7), (state, capture0, capture1, capture2,))
                value_29 = _roots.keep(value_21(value_16, value_18, value_20))
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_30)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__3af00951f2 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__3af00951f2(state, local_t2p_l446_a340583acc_0, local_t2p_l447_55e12650b7_1, local_t2p_l448_5962b1b3fa_2, local_t2p_l449_a4336b834a_3):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__3af00951f2"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__3af00951f2, unit_4e9905632483, unit_c5fed1039dd5
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__3af00951f2:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_4 as unit_4e9905632483
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__3af00951f2 = True
    with state._heap.frame(state, (local_t2p_l446_a340583acc_0, local_t2p_l447_55e12650b7_1, local_t2p_l448_5962b1b3fa_2, local_t2p_l449_a4336b834a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l447_55e12650b7_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l449_a4336b834a_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l446_a340583acc_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l449_a4336b834a_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l449_a4336b834a_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_swap_17a0261205(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__45d2b86a78 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__45d2b86a78(state, local_t2p_l554_0f472eb6b2_0, local_t2p_l555_dfdcbc3755_1, local_t2p_l556_15b400df29_2, local_t2p_l557_e2803761bd_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__45d2b86a78"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__45d2b86a78, unit_a28d0c353178, unit_acda9812ac6f
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__45d2b86a78:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_e as unit_acda9812ac6f
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__45d2b86a78 = True
    with state._heap.frame(state, (local_t2p_l554_0f472eb6b2_0, local_t2p_l555_dfdcbc3755_1, local_t2p_l556_15b400df29_2, local_t2p_l557_e2803761bd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l557_e2803761bd_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("symbol_3255")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l557_e2803761bd_3.get()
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
                value_13 = local_t2p_l557_e2803761bd_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l554_0f472eb6b2_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l555_dfdcbc3755_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l556_15b400df29_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__62dad0f482(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                        value_24 = _Cell(value_23)
                        value_25 = capture1.get()
                        value_26 = _Cell(value_25)
                        value_27 = capture2.get()
                        value_28 = _Cell(value_27)
                        return value_21(value_24, value_26, value_28)
                    return _Function(unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__62dad0f482, invoke, clone, state._function_code(unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__62dad0f482), (state, capture0, capture1, capture2,))
                value_29 = _roots.keep(value_21(value_16, value_18, value_20))
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_30)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__61bc957442 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__61bc957442(state, local_t2p_l566_9f1d9cc683_0, local_t2p_l567_87123bd059_1, local_t2p_l568_4d938ee070_2, local_t2p_l569_e4066fede4_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__61bc957442"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__61bc957442, unit_0855831083a6, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__61bc957442:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_2 as unit_0855831083a6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__61bc957442 = True
    with state._heap.frame(state, (local_t2p_l566_9f1d9cc683_0, local_t2p_l567_87123bd059_1, local_t2p_l568_4d938ee070_2, local_t2p_l569_e4066fede4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l569_e4066fede4_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l569_e4066fede4_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_6, value_10, value_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l569_e4066fede4_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l566_9f1d9cc683_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l567_87123bd059_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l568_4d938ee070_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__a0cd2ac865(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                        value_24 = _Cell(value_23)
                        value_25 = capture1.get()
                        value_26 = _Cell(value_25)
                        value_27 = capture2.get()
                        value_28 = _Cell(value_27)
                        return value_21(value_24, value_26, value_28)
                    return _Function(unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__a0cd2ac865, invoke, clone, state._function_code(unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__a0cd2ac865), (state, capture0, capture1, capture2,))
                value_29 = _roots.keep(value_21(value_16, value_18, value_20))
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_30)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__6aec44a4b2 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__6aec44a4b2(state):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__6aec44a4b2"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__6aec44a4b2, unit_6cd9b1975144
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__6aec44a4b2:
        from harness._translated.units.vendor.loader.src.config import isolate_6513197081 as unit_6cd9b1975144
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__6aec44a4b2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_loader_src_config_isolate_ts_Loca_774eeb3b0a.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
