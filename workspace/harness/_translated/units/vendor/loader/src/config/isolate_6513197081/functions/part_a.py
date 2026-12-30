# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_isolate_ts_t2p__1f1ec2d13e = False
def fn_vendor_loader_src_config_isolate_ts_t2p__1f1ec2d13e(state, local_t2p_l381_1f63369ed3_0, local_t2p_l382_eec980ca0d_1, local_t2p_l383_c3ad26a57c_2, local_t2p_l384_0b8bfe78f7_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__1f1ec2d13e"
    if not _by_value:
        local_t2p_l381_1f63369ed3_0 = local_t2p_l381_1f63369ed3_0._value if not local_t2p_l381_1f63369ed3_0._state else local_t2p_l381_1f63369ed3_0.get()
        local_t2p_l382_eec980ca0d_1 = local_t2p_l382_eec980ca0d_1._value if not local_t2p_l382_eec980ca0d_1._state else local_t2p_l382_eec980ca0d_1.get()
        local_t2p_l383_c3ad26a57c_2 = local_t2p_l383_c3ad26a57c_2._value if not local_t2p_l383_c3ad26a57c_2._state else local_t2p_l383_c3ad26a57c_2.get()
        local_t2p_l384_0b8bfe78f7_3 = local_t2p_l384_0b8bfe78f7_3._value if not local_t2p_l384_0b8bfe78f7_3._state else local_t2p_l384_0b8bfe78f7_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__1f1ec2d13e, unit_a28d0c353178, unit_b9779561961f
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__1f1ec2d13e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_d as unit_b9779561961f
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__1f1ec2d13e = True
    try:
        value_5 = local_t2p_l384_0b8bfe78f7_3
        value_6 = local_t2p_l381_1f63369ed3_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l382_eec980ca0d_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l383_c3ad26a57c_2
        value_11 = _Cell(value_10)
        def value_12(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__f9f019ba07(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                value_18 = capture2._value if not capture2._state else capture2.get()
                value_19 = _Cell(value_18)
                return value_12(value_15, value_17, value_19)
            return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__f9f019ba07, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__f9f019ba07), (state, capture0, capture1, capture2,))
        value_20 = value_12(value_7, value_9, value_11)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__6405d255ba = False
def fn_vendor_loader_src_config_isolate_ts_t2p__6405d255ba(state, local_t2p_l414_2e85eb511f_0, local_t2p_l415_301f0c8f2d_1, local_t2p_l416_80449e707c_2, local_t2p_l417_d86c330bbb_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__6405d255ba"
    if not _by_value:
        local_t2p_l414_2e85eb511f_0 = local_t2p_l414_2e85eb511f_0._value if not local_t2p_l414_2e85eb511f_0._state else local_t2p_l414_2e85eb511f_0.get()
        local_t2p_l415_301f0c8f2d_1 = local_t2p_l415_301f0c8f2d_1._value if not local_t2p_l415_301f0c8f2d_1._state else local_t2p_l415_301f0c8f2d_1.get()
        local_t2p_l416_80449e707c_2 = local_t2p_l416_80449e707c_2._value if not local_t2p_l416_80449e707c_2._state else local_t2p_l416_80449e707c_2.get()
        local_t2p_l417_d86c330bbb_3 = local_t2p_l417_d86c330bbb_3._value if not local_t2p_l417_d86c330bbb_3._state else local_t2p_l417_d86c330bbb_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__6405d255ba, unit_a28d0c353178, unit_ea9546d6fc02
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__6405d255ba:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__6405d255ba = True
    try:
        value_5 = local_t2p_l417_d86c330bbb_3
        value_6 = local_t2p_l417_d86c330bbb_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, "flag1_4535", value_7, True)
        value_9 = local_t2p_l417_d86c330bbb_3
        value_10 = local_t2p_l414_2e85eb511f_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l415_301f0c8f2d_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l416_80449e707c_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__f5df8a4760(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__f5df8a4760, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__f5df8a4760), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__c1f2ac2b0c = False
def fn_vendor_loader_src_config_isolate_ts_t2p__c1f2ac2b0c(state, local_t2p_l483_22f2ebc3d5_0, local_t2p_l484_6f79ce13b2_1, local_t2p_l485_5c45851d91_2, local_t2p_l486_cac44bebe9_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__c1f2ac2b0c"
    if not _by_value:
        local_t2p_l483_22f2ebc3d5_0 = local_t2p_l483_22f2ebc3d5_0._value if not local_t2p_l483_22f2ebc3d5_0._state else local_t2p_l483_22f2ebc3d5_0.get()
        local_t2p_l484_6f79ce13b2_1 = local_t2p_l484_6f79ce13b2_1._value if not local_t2p_l484_6f79ce13b2_1._state else local_t2p_l484_6f79ce13b2_1.get()
        local_t2p_l486_cac44bebe9_3 = local_t2p_l486_cac44bebe9_3._value if not local_t2p_l486_cac44bebe9_3._state else local_t2p_l486_cac44bebe9_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__c1f2ac2b0c, unit_1fbbf905b949, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__c1f2ac2b0c:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_7 as unit_1fbbf905b949
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__c1f2ac2b0c = True
    try:
        value_5 = local_t2p_l484_6f79ce13b2_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l486_cac44bebe9_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l483_22f2ebc3d5_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l486_cac44bebe9_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l486_cac44bebe9_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_swap_a33bf73c4b(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__a7531be1ff = False
def fn_vendor_loader_src_config_isolate_ts_t2p__a7531be1ff(state, local_t2p_l625_0c37b66775_0, local_t2p_l626_61cc1c48af_1, local_t2p_l627_ec02110cf1_2, local_t2p_l628_7e537a3793_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__a7531be1ff"
    if not _by_value:
        local_t2p_l625_0c37b66775_0 = local_t2p_l625_0c37b66775_0._value if not local_t2p_l625_0c37b66775_0._state else local_t2p_l625_0c37b66775_0.get()
        local_t2p_l626_61cc1c48af_1 = local_t2p_l626_61cc1c48af_1._value if not local_t2p_l626_61cc1c48af_1._state else local_t2p_l626_61cc1c48af_1.get()
        local_t2p_l627_ec02110cf1_2 = local_t2p_l627_ec02110cf1_2._value if not local_t2p_l627_ec02110cf1_2._state else local_t2p_l627_ec02110cf1_2.get()
        local_t2p_l628_7e537a3793_3 = local_t2p_l628_7e537a3793_3._value if not local_t2p_l628_7e537a3793_3._state else local_t2p_l628_7e537a3793_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a7531be1ff, unit_a28d0c353178, unit_dde71f1f5d0a
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a7531be1ff:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_9 as unit_dde71f1f5d0a
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a7531be1ff = True
    try:
        value_5 = local_t2p_l628_7e537a3793_3
        value_6 = local_t2p_l628_7e537a3793_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, "delim_3468", value_7, True)
        value_9 = local_t2p_l628_7e537a3793_3
        value_10 = local_t2p_l625_0c37b66775_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l626_61cc1c48af_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l627_ec02110cf1_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__3ad2705e4b(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__3ad2705e4b, invoke, clone, state._function_code(unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__3ad2705e4b), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__735bf50b38 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__735bf50b38(state, local_t2p_l683_80b808841d_0, local_t2p_l684_6b13b4dad6_1, local_t2p_l685_bed57af6b0_2, local_t2p_l686_92366ffb5a_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__735bf50b38"
    if not _by_value:
        local_t2p_l683_80b808841d_0 = local_t2p_l683_80b808841d_0._value if not local_t2p_l683_80b808841d_0._state else local_t2p_l683_80b808841d_0.get()
        local_t2p_l684_6b13b4dad6_1 = local_t2p_l684_6b13b4dad6_1._value if not local_t2p_l684_6b13b4dad6_1._state else local_t2p_l684_6b13b4dad6_1.get()
        local_t2p_l685_bed57af6b0_2 = local_t2p_l685_bed57af6b0_2._value if not local_t2p_l685_bed57af6b0_2._state else local_t2p_l685_bed57af6b0_2.get()
        local_t2p_l686_92366ffb5a_3 = local_t2p_l686_92366ffb5a_3._value if not local_t2p_l686_92366ffb5a_3._state else local_t2p_l686_92366ffb5a_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__735bf50b38, unit_1ff4e8910549, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__735bf50b38:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_8 as unit_1ff4e8910549
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__735bf50b38 = True
    try:
        value_5 = local_t2p_l686_92366ffb5a_3
        value_6 = local_t2p_l686_92366ffb5a_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, "oldMap_3319", value_7, True)
        value_9 = local_t2p_l686_92366ffb5a_3
        value_10 = local_t2p_l683_80b808841d_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l684_6b13b4dad6_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l685_bed57af6b0_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__9c8ce1febb(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__9c8ce1febb, invoke, clone, state._function_code(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__9c8ce1febb), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__a7422f409f = False
def fn_vendor_loader_src_config_isolate_ts_t2p__a7422f409f(state, local_t2p_l742_10aee942ea_0, local_t2p_l743_aba8945b7f_1, local_t2p_l744_2ee26dfba0_2, local_t2p_l745_f8b0d923a9_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__a7422f409f"
    if not _by_value:
        local_t2p_l742_10aee942ea_0 = local_t2p_l742_10aee942ea_0._value if not local_t2p_l742_10aee942ea_0._state else local_t2p_l742_10aee942ea_0.get()
        local_t2p_l743_aba8945b7f_1 = local_t2p_l743_aba8945b7f_1._value if not local_t2p_l743_aba8945b7f_1._state else local_t2p_l743_aba8945b7f_1.get()
        local_t2p_l744_2ee26dfba0_2 = local_t2p_l744_2ee26dfba0_2._value if not local_t2p_l744_2ee26dfba0_2._state else local_t2p_l744_2ee26dfba0_2.get()
        local_t2p_l745_f8b0d923a9_3 = local_t2p_l745_f8b0d923a9_3._value if not local_t2p_l745_f8b0d923a9_3._state else local_t2p_l745_f8b0d923a9_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a7422f409f, unit_1ff4e8910549, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a7422f409f:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_8 as unit_1ff4e8910549
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__a7422f409f = True
    try:
        value_5 = local_t2p_l745_f8b0d923a9_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "name_3072", "name", False, True)
        value_7 = local_t2p_l745_f8b0d923a9_3
        value_8 = local_t2p_l742_10aee942ea_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l743_aba8945b7f_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l744_2ee26dfba0_2
        value_13 = _Cell(value_12)
        def value_14(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__2128031757(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                value_17 = _Cell(value_16)
                value_18 = capture1._value if not capture1._state else capture1.get()
                value_19 = _Cell(value_18)
                value_20 = capture2._value if not capture2._state else capture2.get()
                value_21 = _Cell(value_20)
                return value_14(value_17, value_19, value_21)
            return _Function(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__2128031757, invoke, clone, state._function_code(unit_1ff4e8910549.fn_vendor_loader_src_config_isolate_ts_t2p__2128031757), (state, capture0, capture1, capture2,))
        value_22 = value_14(value_9, value_11, value_13)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_Glob_f575ab0425 = False
def fn_vendor_loader_src_config_isolate_ts_Glob_f575ab0425(state):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_Glob_f575ab0425"
    global _linked_fn_vendor_loader_src_config_isolate_ts_Glob_f575ab0425, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_isolate_ts_Glob_f575ab0425:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_isolate_ts_Glob_f575ab0425 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "GlobalRealm", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
