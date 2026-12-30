# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_7a3d9ab562 = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_7a3d9ab562(state, local_t2p_l90_7eadb0def4_0, local_t2p_l91_73f9084c56_1, local_t2p_l92_887e886a3b_2, local_t2p_l93_bae8f70828_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_7a3d9ab562"
    if not _by_value:
        local_t2p_l90_7eadb0def4_0 = local_t2p_l90_7eadb0def4_0._value if not local_t2p_l90_7eadb0def4_0._state else local_t2p_l90_7eadb0def4_0.get()
        local_t2p_l91_73f9084c56_1 = local_t2p_l91_73f9084c56_1._value if not local_t2p_l91_73f9084c56_1._state else local_t2p_l91_73f9084c56_1.get()
        local_t2p_l93_bae8f70828_3 = local_t2p_l93_bae8f70828_3._value if not local_t2p_l93_bae8f70828_3._state else local_t2p_l93_bae8f70828_3.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_7a3d9ab562, unit_02bafc4f24fa, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_7a3d9ab562:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_2 as unit_02bafc4f24fa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_7a3d9ab562 = True
    try:
        value_5 = local_t2p_l93_bae8f70828_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l90_7eadb0def4_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l91_73f9084c56_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l93_bae8f70828_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l93_bae8f70828_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_fn_da73f64893(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7848ce0304 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_7848ce0304(state, local_t2p_l200_41909c15b8_0, local_t2p_l201_6cec617665_1, local_t2p_l202_29620d5fd4_2, local_t2p_l203_4e0e49947a_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_7848ce0304"
    if not _by_value:
        local_t2p_l200_41909c15b8_0 = local_t2p_l200_41909c15b8_0._value if not local_t2p_l200_41909c15b8_0._state else local_t2p_l200_41909c15b8_0.get()
        local_t2p_l201_6cec617665_1 = local_t2p_l201_6cec617665_1._value if not local_t2p_l201_6cec617665_1._state else local_t2p_l201_6cec617665_1.get()
        local_t2p_l202_29620d5fd4_2 = local_t2p_l202_29620d5fd4_2._value if not local_t2p_l202_29620d5fd4_2._state else local_t2p_l202_29620d5fd4_2.get()
        local_t2p_l203_4e0e49947a_3 = local_t2p_l203_4e0e49947a_3._value if not local_t2p_l203_4e0e49947a_3._state else local_t2p_l203_4e0e49947a_3.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7848ce0304, unit_a28d0c353178, unit_fab99a42d54c
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7848ce0304:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_7 as unit_fab99a42d54c
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7848ce0304 = True
    try:
        value_5 = local_t2p_l203_4e0e49947a_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "name_4230", "name", False, True)
        value_7 = local_t2p_l203_4e0e49947a_3
        value_8 = local_t2p_l200_41909c15b8_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l201_6cec617665_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l202_29620d5fd4_2
        value_13 = _Cell(value_12)
        def value_14(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_as_d8c7212d59(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                value_17 = _Cell(value_16)
                value_18 = capture1._value if not capture1._state else capture1.get()
                value_19 = _Cell(value_18)
                value_20 = capture2._value if not capture2._state else capture2.get()
                value_21 = _Cell(value_20)
                return value_14(value_17, value_19, value_21)
            return _Function(unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_as_d8c7212d59, invoke, clone, state._function_code(unit_fab99a42d54c.fn_vendor_loader_src_config_entry_ts_t2p_as_d8c7212d59), (state, capture0, capture1, capture2,))
        value_22 = value_14(value_9, value_11, value_13)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_a0ebd2ea30 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_a0ebd2ea30(state, local_t2p_l220_e44eb8cb0e_0, local_t2p_l221_d6c300ab65_1, local_t2p_l222_6f0d581dde_2, local_t2p_l223_5ab93ccfa9_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_a0ebd2ea30"
    if not _by_value:
        local_t2p_l220_e44eb8cb0e_0 = local_t2p_l220_e44eb8cb0e_0._value if not local_t2p_l220_e44eb8cb0e_0._state else local_t2p_l220_e44eb8cb0e_0.get()
        local_t2p_l221_d6c300ab65_1 = local_t2p_l221_d6c300ab65_1._value if not local_t2p_l221_d6c300ab65_1._state else local_t2p_l221_d6c300ab65_1.get()
        local_t2p_l222_6f0d581dde_2 = local_t2p_l222_6f0d581dde_2._value if not local_t2p_l222_6f0d581dde_2._state else local_t2p_l222_6f0d581dde_2.get()
        local_t2p_l223_5ab93ccfa9_3 = local_t2p_l223_5ab93ccfa9_3._value if not local_t2p_l223_5ab93ccfa9_3._state else local_t2p_l223_5ab93ccfa9_3.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_a0ebd2ea30, unit_73fb79184e9a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_a0ebd2ea30:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_9 as unit_73fb79184e9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_a0ebd2ea30 = True
    try:
        value_5 = local_t2p_l223_5ab93ccfa9_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "name_4230", "name", False, True)
        value_7 = local_t2p_l223_5ab93ccfa9_3
        value_8 = local_t2p_l220_e44eb8cb0e_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l221_d6c300ab65_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l222_6f0d581dde_2
        value_13 = _Cell(value_12)
        def value_14(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_611039148d(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                value_17 = _Cell(value_16)
                value_18 = capture1._value if not capture1._state else capture1.get()
                value_19 = _Cell(value_18)
                value_20 = capture2._value if not capture2._state else capture2.get()
                value_21 = _Cell(value_20)
                return value_14(value_17, value_19, value_21)
            return _Function(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_611039148d, invoke, clone, state._function_code(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_611039148d), (state, capture0, capture1, capture2,))
        value_22 = value_14(value_9, value_11, value_13)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f8eb247e18 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_f8eb247e18(state, local_t2p_l279_6d31a1df08_0, local_t2p_l280_ccb2842d97_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_f8eb247e18"
    if not _by_value:
        local_t2p_l279_6d31a1df08_0 = local_t2p_l279_6d31a1df08_0._value if not local_t2p_l279_6d31a1df08_0._state else local_t2p_l279_6d31a1df08_0.get()
        local_t2p_l280_ccb2842d97_1 = local_t2p_l280_ccb2842d97_1._value if not local_t2p_l280_ccb2842d97_1._state else local_t2p_l280_ccb2842d97_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f8eb247e18, unit_73fb79184e9a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f8eb247e18:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_9 as unit_73fb79184e9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f8eb247e18 = True
    try:
        value_3 = local_t2p_l280_ccb2842d97_1
        value_4 = local_t2p_l280_ccb2842d97_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:3827:3841:parameterInput", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l280_ccb2842d97_1
        value_8 = local_t2p_l279_6d31a1df08_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_35e8a8ce1e(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_35e8a8ce1e, invoke, clone, state._function_code(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_35e8a8ce1e), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f074f0ecec = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_f074f0ecec(state, local_t2p_l308_3e54626ab3_0, local_t2p_l309_1a90556cb8_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_f074f0ecec"
    if not _by_value:
        local_t2p_l308_3e54626ab3_0 = local_t2p_l308_3e54626ab3_0._value if not local_t2p_l308_3e54626ab3_0._state else local_t2p_l308_3e54626ab3_0.get()
        local_t2p_l309_1a90556cb8_1 = local_t2p_l309_1a90556cb8_1._value if not local_t2p_l309_1a90556cb8_1._state else local_t2p_l309_1a90556cb8_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f074f0ecec, unit_5286cd2fb179, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f074f0ecec:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_a as unit_5286cd2fb179
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f074f0ecec = True
    try:
        value_3 = local_t2p_l309_1a90556cb8_1
        value_4 = local_t2p_l308_3e54626ab3_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_29f00853b8(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_29f00853b8, invoke, clone, state._function_code(unit_5286cd2fb179.fn_vendor_loader_src_config_entry_ts_t2p_as_29f00853b8), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_e689d819c9 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_e689d819c9(state, local_t2p_l331_04a0b96ad3_0, local_t2p_l332_2e8e5cea2c_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_e689d819c9"
    if not _by_value:
        local_t2p_l332_2e8e5cea2c_1 = local_t2p_l332_2e8e5cea2c_1._value if not local_t2p_l332_2e8e5cea2c_1._state else local_t2p_l332_2e8e5cea2c_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_e689d819c9, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_e689d819c9:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_e689d819c9 = True
    try:
        value_3 = local_t2p_l332_2e8e5cea2c_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_me_7e7a7c1e55 = False
def fn_vendor_loader_src_config_entry_ts_t2p_me_7e7a7c1e55(state, local_t2p_l598_9c43c683aa_0, local_t2p_l599_5709d435a3_1, local_t2p_l600_fe6a3b0fe8_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_me_7e7a7c1e55"
    if not _by_value:
        local_t2p_l599_5709d435a3_1 = local_t2p_l599_5709d435a3_1._value if not local_t2p_l599_5709d435a3_1._state else local_t2p_l599_5709d435a3_1.get()
        local_t2p_l600_fe6a3b0fe8_2 = local_t2p_l600_fe6a3b0fe8_2._value if not local_t2p_l600_fe6a3b0fe8_2._state else local_t2p_l600_fe6a3b0fe8_2.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_7e7a7c1e55, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_7e7a7c1e55:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_7e7a7c1e55 = True
    try:
        value_4 = local_t2p_l600_fe6a3b0fe8_2
        local_t2p_l601_17bd24895f_4 = value_4
        value_6 = local_t2p_l601_17bd24895f_4
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = _storage._equal_e18b50ad06c684(value_6, value_7)
        if value_8:
            value_10 = _Vector([], 0)
            local_t2p_l602_35ad8f350d_10 = _Cell(value_10)
            value_12 = local_t2p_l602_35ad8f350d_10
            value_13 = value_12
            value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_13, True)
            value_9 = value_14
        else:
            value_15 = local_t2p_l601_17bd24895f_4
            value_9 = value_15
        value_16 = value_9
        local_t2p_l603_659002e41b_16 = value_16
        value_18 = local_t2p_l599_5709d435a3_1
        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "parent", True)
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "tree", True)
        local_t2p_l604_5c73495b6a_20 = value_20
        value_22 = local_t2p_l604_5c73495b6a_20
        value_23 = "getLocation"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_22, value_24, True)
        local_t2p_l605_f3210bc4db_25 = value_25
        value_27 = local_t2p_l604_5c73495b6a_20
        value_28 = local_t2p_l605_f3210bc4db_25
        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_27, value_28, True)
        local_t2p_l606_548bfca67e_29 = value_29
        value_31 = local_t2p_l606_548bfca67e_29
        value_32 = local_t2p_l604_5c73495b6a_20
        value_33 = local_t2p_l605_f3210bc4db_25
        value_34 = local_t2p_l599_5709d435a3_1
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "options", True)
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "id", True)
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l603_659002e41b_16
        value_39 = _Cell(value_38)
        value_40 = _Vector([value_37, value_39], 2)
        local_t2p_l607_d1388aeabe_40 = _Cell(value_40)
        value_42 = local_t2p_l607_d1388aeabe_40
        value_43 = value_42
        value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_31, value_32, value_33, value_43, True)
        value_45 = value_44
        return value_45
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_46
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_fb8f398b11 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_fb8f398b11(state, local_t2p_l770_844ab64cac_0, local_t2p_l771_ef86241590_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_fb8f398b11"
    if not _by_value:
        local_t2p_l771_ef86241590_1 = local_t2p_l771_ef86241590_1._value if not local_t2p_l771_ef86241590_1._state else local_t2p_l771_ef86241590_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_fb8f398b11, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_fb8f398b11:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_fb8f398b11 = True
    try:
        value_3 = local_t2p_l771_ef86241590_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc(state, value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_dd461260fc = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_dd461260fc(state, local_t2p_l781_c47e86511d_0, local_t2p_l782_9fb05ece17_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_dd461260fc"
    if not _by_value:
        local_t2p_l781_c47e86511d_0 = local_t2p_l781_c47e86511d_0._value if not local_t2p_l781_c47e86511d_0._state else local_t2p_l781_c47e86511d_0.get()
        local_t2p_l782_9fb05ece17_1 = local_t2p_l782_9fb05ece17_1._value if not local_t2p_l782_9fb05ece17_1._state else local_t2p_l782_9fb05ece17_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_dd461260fc, unit_2ba5cc3acfc5, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_dd461260fc:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_1 as unit_2ba5cc3acfc5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_dd461260fc = True
    try:
        value_3 = local_t2p_l782_9fb05ece17_1
        value_4 = local_t2p_l782_9fb05ece17_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        local_t2p_l783_2669cbf378_5 = value_5
        value_7 = "_initTask"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        local_t2p_l784_c1f4f6aa18_8 = value_8
        value_10 = local_t2p_l783_2669cbf378_5
        value_11 = local_t2p_l784_c1f4f6aa18_8
        value_12 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_10, value_11, True)
        local_t2p_l785_e1d90031cb_12 = value_12
        value_14 = local_t2p_l785_e1d90031cb_12
        value_15 = value_14.tag
        value_16 = value_15 == 0
        value_17 = value_16
        if not value_16:
            value_18 = local_t2p_l785_e1d90031cb_12
            value_19 = value_18.tag
            value_20 = value_19 == 1
            value_17 = value_20
        if value_17:
            value_22 = local_t2p_l782_9fb05ece17_1
            value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22, True)
            local_t2p_l786_6ad99cade3_23 = value_23
            value_25 = local_t2p_l786_6ad99cade3_23
            value_26 = "_init"
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
            value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_25, value_27, True)
            local_t2p_l787_046bc2e8f1_28 = value_28
            value_30 = local_t2p_l786_6ad99cade3_23
            value_31 = local_t2p_l787_046bc2e8f1_28
            value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_30, value_31, True)
            local_t2p_l788_cc7389185a_32 = value_32
            value_34 = local_t2p_l788_cc7389185a_32
            value_35 = local_t2p_l786_6ad99cade3_23
            value_36 = local_t2p_l787_046bc2e8f1_28
            value_37 = _Vector([], 0)
            local_t2p_l789_b9b5eeef75_37 = _Cell(value_37)
            value_39 = local_t2p_l789_b9b5eeef75_37
            value_40 = value_39
            value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_34, value_35, value_36, value_40, True)
            value_42 = value_41
            local_t2p_l790_c854a6275b_42 = value_42
            value_44 = local_t2p_l783_2669cbf378_5
            value_45 = local_t2p_l784_c1f4f6aa18_8
            value_46 = local_t2p_l790_c854a6275b_42
            value_47 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_44, value_45, value_46, True, True)
            value_48 = local_t2p_l790_c854a6275b_42
            value_49 = value_48
            value_21 = value_49
        else:
            value_50 = local_t2p_l785_e1d90031cb_12
            value_21 = value_50
        value_51 = value_21
        value_52 = value_51
        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_52, True)
        value_54 = local_t2p_l782_9fb05ece17_1
        value_55 = local_t2p_l781_c47e86511d_0
        value_56 = _Cell(value_55)
        def value_57(capture0):
            def invoke(argument1):
                return unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_a11c21fa12(state, capture0, _Cell(argument1))
            def clone():
                value_58 = capture0._value if not capture0._state else capture0.get()
                value_59 = _Cell(value_58)
                return value_57(value_59)
            return _Function(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_a11c21fa12, invoke, clone, state._function_code(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_a11c21fa12), (state, capture0,))
        value_60 = value_57(value_56)
        value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_54, value_60, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_8fe1cf5d6e = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_8fe1cf5d6e(state, local_t2p_l870_1c97df3b8c_0, local_t2p_l871_93477ab4a2_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_8fe1cf5d6e"
    if not _by_value:
        local_t2p_l870_1c97df3b8c_0 = local_t2p_l870_1c97df3b8c_0._value if not local_t2p_l870_1c97df3b8c_0._state else local_t2p_l870_1c97df3b8c_0.get()
        local_t2p_l871_93477ab4a2_1 = local_t2p_l871_93477ab4a2_1._value if not local_t2p_l871_93477ab4a2_1._state else local_t2p_l871_93477ab4a2_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_8fe1cf5d6e, unit_40369aa6799f, unit_a28d0c353178, unit_cccee44d9889
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_8fe1cf5d6e:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_f as unit_40369aa6799f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_5 as unit_cccee44d9889
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_8fe1cf5d6e = True
    try:
        value_3 = local_t2p_l871_93477ab4a2_1
        value_4 = local_t2p_l870_1c97df3b8c_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_ded419ed5b(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_ded419ed5b, invoke, clone, state._function_code(unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_ded419ed5b), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e(state, value_3, value_9, True)
        value_11 = local_t2p_l871_93477ab4a2_1
        value_12 = local_t2p_l870_1c97df3b8c_0
        value_13 = _Cell(value_12)
        def value_14(capture0):
            def invoke(argument1):
                return unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_as_7a476457b7(state, capture0, _Cell(argument1))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _Cell(value_15)
                return value_14(value_16)
            return _Function(unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_as_7a476457b7, invoke, clone, state._function_code(unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_as_7a476457b7), (state, capture0,))
        value_17 = value_14(value_13)
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_17, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_621f0699e1 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_621f0699e1(state, local_t2p_l874_6b05b47c9c_0, local_t2p_l875_a1e9e482e6_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_621f0699e1"
    if not _by_value:
        local_t2p_l874_6b05b47c9c_0 = local_t2p_l874_6b05b47c9c_0._value if not local_t2p_l874_6b05b47c9c_0._state else local_t2p_l874_6b05b47c9c_0.get()
        local_t2p_l875_a1e9e482e6_1 = local_t2p_l875_a1e9e482e6_1._value if not local_t2p_l875_a1e9e482e6_1._state else local_t2p_l875_a1e9e482e6_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_621f0699e1, unit_5050791fda55, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_621f0699e1:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_4 as unit_5050791fda55
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_621f0699e1 = True
    try:
        value_3 = local_t2p_l875_a1e9e482e6_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "moduleNamespace_9633", "moduleNamespace", True, True)
        value_5 = local_t2p_l875_a1e9e482e6_1
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "plugin_9844", "plugin", False, True)
        value_7 = local_t2p_l875_a1e9e482e6_1
        value_8 = local_t2p_l874_6b05b47c9c_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_5626c6ba3d(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_5626c6ba3d, invoke, clone, state._function_code(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_5626c6ba3d), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value
