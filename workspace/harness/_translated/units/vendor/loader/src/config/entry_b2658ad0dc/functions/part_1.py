# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_32bea56e65 = False
def fn_vendor_loader_src_config_entry_ts_t2p_mo_32bea56e65(state):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_mo_32bea56e65"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_32bea56e65, unit_02e8c38ac988
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_32bea56e65:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_32bea56e65 = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_bf0683cd17 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_bf0683cd17(state, local_t2p_l176_e12fe5541c_0, local_t2p_l177_6943ff4e80_1, local_t2p_l178_3fae759af4_2, local_t2p_l179_3f91bb9e57_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_bf0683cd17"
    if not _by_value:
        local_t2p_l176_e12fe5541c_0 = local_t2p_l176_e12fe5541c_0._value if not local_t2p_l176_e12fe5541c_0._state else local_t2p_l176_e12fe5541c_0.get()
        local_t2p_l177_6943ff4e80_1 = local_t2p_l177_6943ff4e80_1._value if not local_t2p_l177_6943ff4e80_1._state else local_t2p_l177_6943ff4e80_1.get()
        local_t2p_l178_3fae759af4_2 = local_t2p_l178_3fae759af4_2._value if not local_t2p_l178_3fae759af4_2._state else local_t2p_l178_3fae759af4_2.get()
        local_t2p_l179_3f91bb9e57_3 = local_t2p_l179_3f91bb9e57_3._value if not local_t2p_l179_3f91bb9e57_3._state else local_t2p_l179_3f91bb9e57_3.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_bf0683cd17, unit_a28d0c353178, unit_cccee44d9889
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_bf0683cd17:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_5 as unit_cccee44d9889
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_bf0683cd17 = True
    try:
        value_5 = local_t2p_l179_3f91bb9e57_3
        value_6 = local_t2p_l179_3f91bb9e57_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = local_t2p_l176_e12fe5541c_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l177_6943ff4e80_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l178_3fae759af4_2
        value_13 = _Cell(value_12)
        def value_14(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_f7bcb56d85(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                value_17 = _Cell(value_16)
                value_18 = capture1._value if not capture1._state else capture1.get()
                value_19 = _Cell(value_18)
                value_20 = capture2._value if not capture2._state else capture2.get()
                value_21 = _Cell(value_20)
                return value_14(value_17, value_19, value_21)
            return _Function(unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_f7bcb56d85, invoke, clone, state._function_code(unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_f7bcb56d85), (state, capture0, capture1, capture2,))
        value_22 = value_14(value_9, value_11, value_13)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_5, value_7, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_743ccc77e2 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_743ccc77e2(state, local_t2p_l240_b2de68daa3_0, local_t2p_l241_ea025e53d8_1, local_t2p_l242_b6edf2537f_2, local_t2p_l243_ca8ea9adc4_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_743ccc77e2"
    if not _by_value:
        local_t2p_l240_b2de68daa3_0 = local_t2p_l240_b2de68daa3_0._value if not local_t2p_l240_b2de68daa3_0._state else local_t2p_l240_b2de68daa3_0.get()
        local_t2p_l241_ea025e53d8_1 = local_t2p_l241_ea025e53d8_1._value if not local_t2p_l241_ea025e53d8_1._state else local_t2p_l241_ea025e53d8_1.get()
        local_t2p_l242_b6edf2537f_2 = local_t2p_l242_b6edf2537f_2._value if not local_t2p_l242_b6edf2537f_2._state else local_t2p_l242_b6edf2537f_2.get()
        local_t2p_l243_ca8ea9adc4_3 = local_t2p_l243_ca8ea9adc4_3._value if not local_t2p_l243_ca8ea9adc4_3._state else local_t2p_l243_ca8ea9adc4_3.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_743ccc77e2, unit_40369aa6799f, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_743ccc77e2:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_f as unit_40369aa6799f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_743ccc77e2 = True
    try:
        value_5 = local_t2p_l243_ca8ea9adc4_3
        value_6 = local_t2p_l243_ca8ea9adc4_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6, True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "fiber", True)
        local_t2p_l244_a1c0e986e2_8 = _Cell(value_8)
        while True:
            value_10 = True
            if not value_10:
                break
            try:
                value_11 = local_t2p_l244_a1c0e986e2_8._value if not local_t2p_l244_a1c0e986e2_8._state else local_t2p_l244_a1c0e986e2_8.get()
                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
                if value_12:
                    value_13 = local_t2p_l243_ca8ea9adc4_3
                    value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_13, True)
                    value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "fiber", True)
                    value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "isDisposed", True)
                    value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
                    value_18 = not (value_17)
                    value_19 = value_18
                    value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
                    local_t2p_l244_a1c0e986e2_8._value = value_20
                    local_t2p_l244_a1c0e986e2_8._state = 0
                else:
                    raise _Break()
                value_21 = local_t2p_l244_a1c0e986e2_8._value if not local_t2p_l244_a1c0e986e2_8._state else local_t2p_l244_a1c0e986e2_8.get()
                value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_21, True)
                if value_22:
                    value_23 = local_t2p_l241_ea025e53d8_1
                    value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23, True)
                    local_t2p_l245_2dbae27358_24 = value_24
                    value_26 = local_t2p_l245_2dbae27358_24
                    value_27 = "includes"
                    value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                    value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_26, value_28, True)
                    local_t2p_l246_0cb76d6b74_29 = value_29
                    value_31 = local_t2p_l245_2dbae27358_24
                    value_32 = local_t2p_l246_0cb76d6b74_29
                    value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_31, value_32, True)
                    local_t2p_l247_8ba40fafca_33 = value_33
                    value_35 = local_t2p_l247_8ba40fafca_33
                    value_36 = local_t2p_l245_2dbae27358_24
                    value_37 = local_t2p_l246_0cb76d6b74_29
                    value_38 = "config"
                    value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
                    value_40 = _Cell(value_39)
                    value_41 = _Vector([value_40], 1)
                    local_t2p_l248_babe08786a_41 = _Cell(value_41)
                    value_43 = local_t2p_l248_babe08786a_41
                    value_44 = value_43
                    value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_35, value_36, value_37, value_44, True)
                    value_46 = value_45
                    local_t2p_l249_fdaedc4341_46 = value_46
                    value_48 = local_t2p_l249_fdaedc4341_46
                    value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_48, True)
                    if value_49:
                        value_51 = local_t2p_l249_fdaedc4341_46
                        value_50 = value_51
                    else:
                        value_52 = local_t2p_l243_ca8ea9adc4_3
                        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_52, True)
                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_53, "options", True)
                        value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_54, "group", True)
                        value_50 = value_55
                    value_56 = value_50
                    local_t2p_l244_a1c0e986e2_8._value = value_56
                    local_t2p_l244_a1c0e986e2_8._state = 0
                else:
                    raise _Break()
                raise _Break()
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
        value_57 = local_t2p_l244_a1c0e986e2_8._value if not local_t2p_l244_a1c0e986e2_8._state else local_t2p_l244_a1c0e986e2_8.get()
        value_58 = value_57
        value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_58, True)
        value_60 = local_t2p_l243_ca8ea9adc4_3
        value_61 = local_t2p_l240_b2de68daa3_0
        value_62 = _Cell(value_61)
        value_63 = local_t2p_l241_ea025e53d8_1
        value_64 = _Cell(value_63)
        value_65 = local_t2p_l242_b6edf2537f_2
        value_66 = _Cell(value_65)
        def value_67(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_as_8b0c74f3ee(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_68 = capture0._value if not capture0._state else capture0.get()
                value_69 = _storage._copy_e18b50ad06c684(value_68, True)
                value_70 = _Cell(value_69)
                value_71 = capture1._value if not capture1._state else capture1.get()
                value_72 = _Cell(value_71)
                value_73 = capture2._value if not capture2._state else capture2.get()
                value_74 = _Cell(value_73)
                return value_67(value_70, value_72, value_74)
            return _Function(unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_as_8b0c74f3ee, invoke, clone, state._function_code(unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_as_8b0c74f3ee), (state, capture0, capture1, capture2,))
        value_75 = value_67(value_62, value_64, value_66)
        value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_60, value_75, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_66b05ed1ea = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_66b05ed1ea(state, local_t2p_l275_13f950b6f8_0, local_t2p_l276_55f02fefb6_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_66b05ed1ea"
    if not _by_value:
        local_t2p_l275_13f950b6f8_0 = local_t2p_l275_13f950b6f8_0._value if not local_t2p_l275_13f950b6f8_0._state else local_t2p_l275_13f950b6f8_0.get()
        local_t2p_l276_55f02fefb6_1 = local_t2p_l276_55f02fefb6_1._value if not local_t2p_l276_55f02fefb6_1._state else local_t2p_l276_55f02fefb6_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_66b05ed1ea, unit_5286cd2fb179, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_66b05ed1ea:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_a as unit_5286cd2fb179
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_66b05ed1ea = True
    try:
        value_3 = local_t2p_l276_55f02fefb6_1
        value_4 = local_t2p_l275_13f950b6f8_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_32f09dc0c2(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_32f09dc0c2, invoke, clone, state._function_code(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_32f09dc0c2), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_1db10a5766 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_1db10a5766(state, local_t2p_l325_70cef00322_0, local_t2p_l326_c078a6d1d4_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_1db10a5766"
    if not _by_value:
        local_t2p_l325_70cef00322_0 = local_t2p_l325_70cef00322_0._value if not local_t2p_l325_70cef00322_0._state else local_t2p_l325_70cef00322_0.get()
        local_t2p_l326_c078a6d1d4_1 = local_t2p_l326_c078a6d1d4_1._value if not local_t2p_l326_c078a6d1d4_1._state else local_t2p_l326_c078a6d1d4_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_1db10a5766, unit_51fda80c043a, unit_73fb79184e9a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_1db10a5766:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_9 as unit_73fb79184e9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_1db10a5766 = True
    try:
        value_3 = local_t2p_l326_c078a6d1d4_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "context", True)
        local_t2p_l327_e6eb69a503_5 = value_5
        value_7 = local_t2p_l327_e6eb69a503_5
        value_8 = "emit"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l328_670452ffce_10 = value_10
        value_12 = local_t2p_l327_e6eb69a503_5
        value_13 = local_t2p_l328_670452ffce_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l329_66e44cccec_14 = value_14
        value_16 = local_t2p_l329_66e44cccec_14
        value_17 = local_t2p_l327_e6eb69a503_5
        value_18 = local_t2p_l328_670452ffce_10
        value_19 = "loader/partial-dispose"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l326_c078a6d1d4_1
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22, True)
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l326_c078a6d1d4_1
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_25, "legacy_4640", True)
        value_27 = _Cell(value_26)
        value_28 = True
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_28,))
        value_30 = _Cell(value_29)
        value_31 = _Vector([value_21, value_24, value_27, value_30], 4)
        local_t2p_l330_a7a556d2e6_31 = _Cell(value_31)
        value_33 = local_t2p_l330_a7a556d2e6_31
        value_34 = value_33
        value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_34, True)
        value_36 = value_35
        value_37 = local_t2p_l326_c078a6d1d4_1
        value_38 = local_t2p_l325_70cef00322_0
        value_39 = _Cell(value_38)
        def value_40(capture0):
            def invoke(argument1):
                return unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_31aac2d1ec(state, capture0, _Cell(argument1))
            def clone():
                value_41 = capture0._value if not capture0._state else capture0.get()
                value_42 = _Cell(value_41)
                return value_40(value_42)
            return _Function(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_31aac2d1ec, invoke, clone, state._function_code(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_31aac2d1ec), (state, capture0,))
        value_43 = value_40(value_39)
        value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_37, value_43, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_37e0afd467 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_37e0afd467(state, local_t2p_l463_04970c883d_0, local_t2p_l464_06b95a23fa_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_37e0afd467"
    if not _by_value:
        local_t2p_l463_04970c883d_0 = local_t2p_l463_04970c883d_0._value if not local_t2p_l463_04970c883d_0._state else local_t2p_l463_04970c883d_0.get()
        local_t2p_l464_06b95a23fa_1 = local_t2p_l464_06b95a23fa_1._value if not local_t2p_l464_06b95a23fa_1._state else local_t2p_l464_06b95a23fa_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_37e0afd467, unit_61a42b034eaa, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_37e0afd467:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_b as unit_61a42b034eaa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_37e0afd467 = True
    try:
        value_3 = local_t2p_l464_06b95a23fa_1
        value_4 = local_t2p_l464_06b95a23fa_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "force_4613", value_5, True)
        value_7 = local_t2p_l464_06b95a23fa_1
        value_8 = local_t2p_l463_04970c883d_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_a824e2a0df(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_a824e2a0df, invoke, clone, state._function_code(unit_61a42b034eaa.fn_vendor_loader_src_config_entry_ts_t2p_as_a824e2a0df), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_fd22e102e8 = False
def fn_vendor_loader_src_config_entry_ts_t2p_fn_fd22e102e8(state, local_t2p_l611_023b6f0a0f_0, local_t2p_l612_762577214f_1, local_t2p_l613_d8b1291d46_2, local_t2p_l614_a15f3c9119_3, local_t2p_l615_35d3ad9da5_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_fn_fd22e102e8"
    if not _by_value:
        local_t2p_l612_762577214f_1 = local_t2p_l612_762577214f_1._value if not local_t2p_l612_762577214f_1._state else local_t2p_l612_762577214f_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_fd22e102e8, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_fd22e102e8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_fd22e102e8 = True
    try:
        value_6 = local_t2p_l612_762577214f_1
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "parent", True)
        local_t2p_l616_95e6760c10_7 = value_7
        value_9 = local_t2p_l616_95e6760c10_7
        value_10 = "getOuterStack"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l617_d121c3d9aa_12 = value_12
        value_14 = local_t2p_l616_95e6760c10_7
        value_15 = local_t2p_l617_d121c3d9aa_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l618_d76d2823e2_16 = value_16
        value_18 = local_t2p_l618_d76d2823e2_16
        value_19 = local_t2p_l616_95e6760c10_7
        value_20 = local_t2p_l617_d121c3d9aa_12
        value_21 = local_t2p_l612_762577214f_1
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "options", True)
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "id", True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l619_1075a75d17_25 = _Cell(value_25)
        value_27 = local_t2p_l619_1075a75d17_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_28, True)
        value_30 = value_29
        return value_30
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_a04a76ed78 = False
def fn_vendor_loader_src_config_entry_ts_t2p_fn_a04a76ed78(state, local_t2p_l644_1fb6468999_0, local_t2p_l645_e74e9d1d11_1, local_t2p_l646_9f9576e58c_2, local_t2p_l647_f7fab69391_3, local_t2p_l648_ad779565a6_4, local_t2p_l649_05842a0753_5, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_fn_a04a76ed78"
    if not _by_value:
        local_t2p_l645_e74e9d1d11_1 = local_t2p_l645_e74e9d1d11_1._value if not local_t2p_l645_e74e9d1d11_1._state else local_t2p_l645_e74e9d1d11_1.get()
        local_t2p_l649_05842a0753_5 = local_t2p_l649_05842a0753_5._value if not local_t2p_l649_05842a0753_5._state else local_t2p_l649_05842a0753_5.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_a04a76ed78, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_a04a76ed78:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_a04a76ed78 = True
    try:
        value_7 = local_t2p_l645_e74e9d1d11_1
        local_t2p_l650_18d74559bc_7 = value_7
        value_9 = local_t2p_l650_18d74559bc_7
        value_10 = "getLocation"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l651_34cfb1359f_12 = value_12
        value_14 = local_t2p_l650_18d74559bc_7
        value_15 = local_t2p_l651_34cfb1359f_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l652_5894f26a25_16 = value_16
        value_18 = local_t2p_l652_5894f26a25_16
        value_19 = local_t2p_l650_18d74559bc_7
        value_20 = local_t2p_l651_34cfb1359f_12
        value_21 = _Vector([], 0)
        local_t2p_l653_07b27e793e_21 = _Cell(value_21)
        value_23 = local_t2p_l653_07b27e793e_21._value if not local_t2p_l653_07b27e793e_21._state else local_t2p_l653_07b27e793e_21.get()
        value_24 = "config"
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
        value_26 = value_23.capacity
        try:
            value_23.cells.append(_Cell(value_25))
            value_27 = len(value_23.cells)
            value_23.capacity = value_26 if value_27 <= value_26 else max(value_27, max(1, value_26 * 2))
            if value_23.capacity != value_26:
                value_23.owner = object()
        except (MemoryError, OverflowError):
            raise PortableFault(1, None)
        value_28 = local_t2p_l653_07b27e793e_21
        value_29 = local_t2p_l649_05842a0753_5
        value_30 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_28, value_29, True)
        value_31 = local_t2p_l653_07b27e793e_21
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_32, True)
        value_34 = _Cell(value_33)
        value_35 = _Vector([value_34], 1)
        local_t2p_l654_678a640f03_35 = _Cell(value_35)
        value_37 = local_t2p_l654_678a640f03_35
        value_38 = value_37
        value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_38, True)
        value_40 = value_39
        return value_40
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_me_84da873b20 = False
def fn_vendor_loader_src_config_entry_ts_t2p_me_84da873b20(state, local_t2p_l661_e945fede9b_0, local_t2p_l662_a458eb8ed8_1, local_t2p_l663_97fcd78a94_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_me_84da873b20"
    if not _by_value:
        local_t2p_l661_e945fede9b_0 = local_t2p_l661_e945fede9b_0._value if not local_t2p_l661_e945fede9b_0._state else local_t2p_l661_e945fede9b_0.get()
        local_t2p_l662_a458eb8ed8_1 = local_t2p_l662_a458eb8ed8_1._value if not local_t2p_l662_a458eb8ed8_1._state else local_t2p_l662_a458eb8ed8_1.get()
        local_t2p_l663_97fcd78a94_2 = local_t2p_l663_97fcd78a94_2._value if not local_t2p_l663_97fcd78a94_2._state else local_t2p_l663_97fcd78a94_2.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_84da873b20, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_d7b471c6ca99, unit_f0ba9b9a908a, unit_f2de9e85d636, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_84da873b20:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_0 as unit_d7b471c6ca99
        from harness._translated.units.vendor.loader.src.config import utils_f1a458bdbd as unit_f0ba9b9a908a
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_c as unit_f2de9e85d636
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_84da873b20 = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "frames", False, True)
        local_t2p_l664_0e5f0726fa_4 = value_4
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "issues", False, True)
        local_t2p_l665_f03452befc_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "locate", False, True)
        local_t2p_l666_e16dd55cc3_8 = value_8
        value_10 = local_t2p_l664_0e5f0726fa_4
        value_11 = local_t2p_l662_a458eb8ed8_1
        local_t2p_l667_78a377b956_11 = value_11
        value_13 = local_t2p_l667_78a377b956_11
        value_14 = "getOuterStack"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_13, value_15, True)
        local_t2p_l668_105b601752_16 = value_16
        value_18 = local_t2p_l667_78a377b956_11
        value_19 = local_t2p_l668_105b601752_16
        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_18, value_19, True)
        local_t2p_l669_b5eb9cb06d_20 = value_20
        value_22 = local_t2p_l669_b5eb9cb06d_20
        value_23 = local_t2p_l667_78a377b956_11
        value_24 = local_t2p_l668_105b601752_16
        value_25 = _Vector([], 0)
        local_t2p_l670_82db0306ec_25 = _Cell(value_25)
        value_27 = local_t2p_l670_82db0306ec_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_22, value_23, value_24, value_28, True)
        value_30 = value_29
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_30, True)
        value_32 = local_t2p_l664_0e5f0726fa_4
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32, True)
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "length", True)
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_34, True)
        value_36 = not (value_35)
        value_37 = value_36
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_38, True)
        if value_39:
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_40
        else:
            pass
        value_41 = local_t2p_l665_f03452befc_6
        value_42 = local_t2p_l663_97fcd78a94_2
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_42, "issues", True)
        local_t2p_l671_de96e09137_43 = value_43
        value_45 = local_t2p_l671_de96e09137_43
        value_46 = "map"
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
        value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_45, value_47, True)
        local_t2p_l672_cebd02ed0f_48 = value_48
        value_50 = local_t2p_l671_de96e09137_43
        value_51 = local_t2p_l672_cebd02ed0f_48
        value_52 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_50, value_51, True)
        local_t2p_l673_c96414d41c_52 = value_52
        value_54 = local_t2p_l673_c96414d41c_52
        value_55 = local_t2p_l671_de96e09137_43
        value_56 = local_t2p_l672_cebd02ed0f_48
        value_57 = local_t2p_l661_e945fede9b_0
        value_58 = _Cell(value_57)
        def value_59(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_ca_276ba570db(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_60 = capture0._value if not capture0._state else capture0.get()
                value_61 = _Cell(value_60)
                return value_59(value_61)
            return _Function(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_ca_276ba570db, invoke, clone, state._function_code(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_ca_276ba570db), (state, capture0,))
        value_62 = value_59(value_58)
        value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_62, True)
        value_64 = _Cell(value_63)
        value_65 = _Vector([value_64], 1)
        local_t2p_l674_d1ce2788bf_65 = _Cell(value_65)
        value_67 = local_t2p_l674_d1ce2788bf_65
        value_68 = value_67
        value_69 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_54, value_55, value_56, value_68, True)
        value_70 = value_69
        value_71 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_41, value_70, True)
        value_72 = local_t2p_l666_e16dd55cc3_8
        value_73 = local_t2p_l661_e945fede9b_0
        value_74 = _Cell(value_73)
        value_75 = local_t2p_l662_a458eb8ed8_1
        value_76 = _Cell(value_75)
        def value_77(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_ca_983ab8fe95(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_78 = capture0._value if not capture0._state else capture0.get()
                value_79 = _Cell(value_78)
                value_80 = capture1._value if not capture1._state else capture1.get()
                value_81 = _storage._copy_e18b50ad06c684(value_80, True)
                value_82 = _Cell(value_81)
                return value_77(value_79, value_82)
            return _Function(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_ca_983ab8fe95, invoke, clone, state._function_code(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_ca_983ab8fe95), (state, capture0, capture1,))
        value_83 = value_77(value_74, value_76)
        value_84 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "locate", 1.0, "", False, True, value_83, True)
        value_85 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_72, value_84, True)
        value_86 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
        value_86 = value_86._value if not value_86._state else value_86.get()
        value_87 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_86, "relocate", "relocate", True)
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_89 = local_t2p_l663_97fcd78a94_2
        value_90 = _Cell(value_89)
        value_91 = state.global_vendor_loader_src_config_utils_ts_t2p_mo_a45689dff7
        value_91 = value_91._value if not value_91._state else value_91.get()
        value_92 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_91, "formatIssues", "formatIssues", True)
        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_94 = "invalid config"
        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
        value_96 = _Cell(value_95)
        value_97 = local_t2p_l665_f03452befc_6
        value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97, True)
        value_99 = _Cell(value_98)
        value_100 = local_t2p_l666_e16dd55cc3_8
        value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_100, True)
        value_102 = _Cell(value_101)
        value_103 = _Vector([value_96, value_99, value_102], 3)
        local_t2p_l675_4094721b58_103 = _Cell(value_103)
        value_105 = local_t2p_l675_4094721b58_103
        value_106 = value_105
        value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_92, value_93, value_106, "formatIssues", True, True)
        value_108 = _Cell(value_107)
        value_109 = local_t2p_l664_0e5f0726fa_4
        value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_109, True)
        value_111 = _Cell(value_110)
        value_112 = _Vector([value_90, value_108, value_111], 3)
        local_t2p_l676_0cbaeab165_112 = _Cell(value_112)
        value_114 = local_t2p_l676_0cbaeab165_112
        value_115 = value_114
        value_116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_87, value_88, value_115, "relocate", True, True)
        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_117
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_5f14fe6b1d = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_5f14fe6b1d(state, local_t2p_l719_923b901014_0, local_t2p_l720_5eb1284116_1, local_t2p_l721_7cc20d5e03_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_5f14fe6b1d"
    if not _by_value:
        local_t2p_l719_923b901014_0 = local_t2p_l719_923b901014_0._value if not local_t2p_l719_923b901014_0._state else local_t2p_l719_923b901014_0.get()
        local_t2p_l720_5eb1284116_1 = local_t2p_l720_5eb1284116_1._value if not local_t2p_l720_5eb1284116_1._state else local_t2p_l720_5eb1284116_1.get()
        local_t2p_l721_7cc20d5e03_2 = local_t2p_l721_7cc20d5e03_2._value if not local_t2p_l721_7cc20d5e03_2._state else local_t2p_l721_7cc20d5e03_2.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_5f14fe6b1d, unit_51fda80c043a, unit_5286cd2fb179
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_5f14fe6b1d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_a as unit_5286cd2fb179
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_5f14fe6b1d = True
    try:
        value_4 = local_t2p_l719_923b901014_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l720_5eb1284116_1
        value_7 = local_t2p_l721_7cc20d5e03_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_me_7c5ba41ca1(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_a11c21fa12 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_a11c21fa12(state, local_t2p_l779_c8c1da2317_0, local_t2p_l780_fbfd6948bc_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_a11c21fa12"
    if not _by_value:
        local_t2p_l779_c8c1da2317_0 = local_t2p_l779_c8c1da2317_0._value if not local_t2p_l779_c8c1da2317_0._state else local_t2p_l779_c8c1da2317_0.get()
        local_t2p_l780_fbfd6948bc_1 = local_t2p_l780_fbfd6948bc_1._value if not local_t2p_l780_fbfd6948bc_1._state else local_t2p_l780_fbfd6948bc_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_a11c21fa12, unit_a28d0c353178, unit_d7b471c6ca99
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_a11c21fa12:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_0 as unit_d7b471c6ca99
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_a11c21fa12 = True
    try:
        value_3 = local_t2p_l780_fbfd6948bc_1
        value_4 = local_t2p_l780_fbfd6948bc_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l779_c8c1da2317_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_as_67fa368a30(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_as_67fa368a30, invoke, clone, state._function_code(unit_d7b471c6ca99.fn_vendor_loader_src_config_entry_ts_t2p_as_67fa368a30), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts__initi_97f9e4df63 = False
def fn_vendor_loader_src_config_entry_ts__initi_97f9e4df63(state) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts__initi_97f9e4df63"
    global _linked_fn_vendor_loader_src_config_entry_ts__initi_97f9e4df63, unit_28da8ff7f522, unit_40369aa6799f, unit_5f1acd6a945c, unit_74c57addc6ff, unit_d8d0bbb06088, unit_fa6768f26563, unit_fab99a42d54c
    if not _linked_fn_vendor_loader_src_config_entry_ts__initi_97f9e4df63:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_e as unit_28da8ff7f522
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_f as unit_40369aa6799f
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.loader.src.config import entry_b2658ad0dc as unit_74c57addc6ff
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_7 as unit_fab99a42d54c
        _linked_fn_vendor_loader_src_config_entry_ts__initi_97f9e4df63 = True
    try:
        value_1 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_mo_e4d36fb173(state)
            def clone():
                return value_2()
            return _Function(unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_mo_e4d36fb173, invoke, clone, state._function_code(unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_mo_e4d36fb173), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_mo_189d8f10f0(state)
            def clone():
                return value_4()
            return _Function(unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_mo_189d8f10f0, invoke, clone, state._function_code(unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_mo_189d8f10f0), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_28da8ff7f522.fn_vendor_loader_src_config_entry_ts_t2p_mo_477400119c(state)
            def clone():
                return value_8()
            return _Function(unit_28da8ff7f522.fn_vendor_loader_src_config_entry_ts_t2p_mo_477400119c, invoke, clone, state._function_code(unit_28da8ff7f522.fn_vendor_loader_src_config_entry_ts_t2p_mo_477400119c), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_mo_bea580ab89(state)
            def clone():
                return value_10()
            return _Function(unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_mo_bea580ab89, invoke, clone, state._function_code(unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_mo_bea580ab89), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_vendor_loader_src_config_entry_ts_t2p_mo_d3ca4d3e8b
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "vendor/loader/src/config/entry.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_76b1662fa2 = False
def fn_vendor_loader_src_config_entry_ts_t2p_mo_76b1662fa2(state):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_mo_76b1662fa2"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_76b1662fa2, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_76b1662fa2:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_mo_76b1662fa2 = True
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value
