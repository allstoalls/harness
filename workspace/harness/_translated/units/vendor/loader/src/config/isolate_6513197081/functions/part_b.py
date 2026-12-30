# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_isolate_ts_t2p__710699dac9 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__710699dac9(state, local_t2p_l143_6d81c35155_0, local_t2p_l144_afba9a0f90_1, local_t2p_l145_0cd52f4c23_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__710699dac9"
    if not _by_value:
        local_t2p_l144_afba9a0f90_1 = local_t2p_l144_afba9a0f90_1._value if not local_t2p_l144_afba9a0f90_1._state else local_t2p_l144_afba9a0f90_1.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__710699dac9, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__710699dac9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__710699dac9 = True
    try:
        value_4 = local_t2p_l144_afba9a0f90_1
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l146_e0c98ecf34_5 = value_5
        value_7 = local_t2p_l146_e0c98ecf34_5
        value_8 = "create"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l147_f90dc91665_10 = value_10
        value_12 = local_t2p_l146_e0c98ecf34_5
        value_13 = local_t2p_l147_f90dc91665_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l148_6d4368a803_14 = value_14
        value_16 = local_t2p_l148_6d4368a803_14
        value_17 = local_t2p_l146_e0c98ecf34_5
        value_18 = local_t2p_l147_f90dc91665_10
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l149_a3697c3e83_21 = _Cell(value_21)
        value_23 = local_t2p_l149_a3697c3e83_21
        value_24 = value_23
        value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_24, True)
        value_26 = value_25
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_4, "store", value_26, True)
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_28
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__b11f718ab3 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__b11f718ab3(state, local_t2p_l175_9a4619eb6b_0, local_t2p_l176_e12fe5541c_1, local_t2p_l177_6943ff4e80_2, local_t2p_l178_3fae759af4_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__b11f718ab3"
    if not _by_value:
        local_t2p_l175_9a4619eb6b_0 = local_t2p_l175_9a4619eb6b_0._value if not local_t2p_l175_9a4619eb6b_0._state else local_t2p_l175_9a4619eb6b_0.get()
        local_t2p_l176_e12fe5541c_1 = local_t2p_l176_e12fe5541c_1._value if not local_t2p_l176_e12fe5541c_1._state else local_t2p_l176_e12fe5541c_1.get()
        local_t2p_l177_6943ff4e80_2 = local_t2p_l177_6943ff4e80_2._value if not local_t2p_l177_6943ff4e80_2._state else local_t2p_l177_6943ff4e80_2.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b11f718ab3, unit_22d61b347086
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b11f718ab3:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_f as unit_22d61b347086
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b11f718ab3 = True
    try:
        value_5 = local_t2p_l175_9a4619eb6b_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l177_6943ff4e80_2
        value_8 = local_t2p_l176_e12fe5541c_1
        value_9 = _Cell(value_8)
        value_10 = unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__445ed7c152(state, value_6, value_7, value_9, True)
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__ed91f535a6 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__ed91f535a6(state, local_t2p_l185_cf50a3ed13_0, local_t2p_l186_9ff616a9ae_1, local_t2p_l187_a8ac76b31e_2, local_t2p_l188_42f5e9db0d_3, local_t2p_l189_8a5c294126_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__ed91f535a6"
    if not _by_value:
        local_t2p_l185_cf50a3ed13_0 = local_t2p_l185_cf50a3ed13_0._value if not local_t2p_l185_cf50a3ed13_0._state else local_t2p_l185_cf50a3ed13_0.get()
        local_t2p_l186_9ff616a9ae_1 = local_t2p_l186_9ff616a9ae_1._value if not local_t2p_l186_9ff616a9ae_1._state else local_t2p_l186_9ff616a9ae_1.get()
        local_t2p_l187_a8ac76b31e_2 = local_t2p_l187_a8ac76b31e_2._value if not local_t2p_l187_a8ac76b31e_2._state else local_t2p_l187_a8ac76b31e_2.get()
        local_t2p_l188_42f5e9db0d_3 = local_t2p_l188_42f5e9db0d_3._value if not local_t2p_l188_42f5e9db0d_3._state else local_t2p_l188_42f5e9db0d_3.get()
        local_t2p_l189_8a5c294126_4 = local_t2p_l189_8a5c294126_4._value if not local_t2p_l189_8a5c294126_4._state else local_t2p_l189_8a5c294126_4.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ed91f535a6, unit_51fda80c043a, unit_b9779561961f, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ed91f535a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_d as unit_b9779561961f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ed91f535a6 = True
    try:
        value_6 = local_t2p_l185_cf50a3ed13_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l187_a8ac76b31e_2
        value_9 = local_t2p_l186_9ff616a9ae_1
        value_10 = local_t2p_l188_42f5e9db0d_3
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
        value_12 = local_t2p_l189_8a5c294126_4
        value_13 = unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__f8f28303e5(state, value_7, value_8, value_9, value_11, value_12, True)
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__d0c11da06e = False
def fn_vendor_loader_src_config_isolate_ts_t2p__d0c11da06e(state, local_t2p_l293_f687b2b006_0, local_t2p_l294_45012bf809_1, local_t2p_l295_2000fa4f39_2, local_t2p_l296_e9b6d1fa5b_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__d0c11da06e"
    if not _by_value:
        local_t2p_l293_f687b2b006_0 = local_t2p_l293_f687b2b006_0._value if not local_t2p_l293_f687b2b006_0._state else local_t2p_l293_f687b2b006_0.get()
        local_t2p_l294_45012bf809_1 = local_t2p_l294_45012bf809_1._value if not local_t2p_l294_45012bf809_1._state else local_t2p_l294_45012bf809_1.get()
        local_t2p_l295_2000fa4f39_2 = local_t2p_l295_2000fa4f39_2._value if not local_t2p_l295_2000fa4f39_2._state else local_t2p_l295_2000fa4f39_2.get()
        local_t2p_l296_e9b6d1fa5b_3 = local_t2p_l296_e9b6d1fa5b_3._value if not local_t2p_l296_e9b6d1fa5b_3._state else local_t2p_l296_e9b6d1fa5b_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d0c11da06e, unit_4e9905632483, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d0c11da06e:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_4 as unit_4e9905632483
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__d0c11da06e = True
    try:
        value_5 = local_t2p_l296_e9b6d1fa5b_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "name_5236", "name", False, True)
        value_7 = local_t2p_l296_e9b6d1fa5b_3
        value_8 = local_t2p_l293_f687b2b006_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l294_45012bf809_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l295_2000fa4f39_2
        value_13 = _Cell(value_12)
        def value_14(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__6df5114a7c(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                value_17 = _Cell(value_16)
                value_18 = capture1._value if not capture1._state else capture1.get()
                value_19 = _Cell(value_18)
                value_20 = capture2._value if not capture2._state else capture2.get()
                value_21 = _Cell(value_20)
                return value_14(value_17, value_19, value_21)
            return _Function(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__6df5114a7c, invoke, clone, state._function_code(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__6df5114a7c), (state, capture0, capture1, capture2,))
        value_22 = value_14(value_9, value_11, value_13)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__ad0b95bca7 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__ad0b95bca7(state, local_t2p_l450_ac16e4845a_0, local_t2p_l451_be64301109_1, local_t2p_l452_bb5b1c697e_2, local_t2p_l453_89415d9cf4_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__ad0b95bca7"
    if not _by_value:
        local_t2p_l450_ac16e4845a_0 = local_t2p_l450_ac16e4845a_0._value if not local_t2p_l450_ac16e4845a_0._state else local_t2p_l450_ac16e4845a_0.get()
        local_t2p_l451_be64301109_1 = local_t2p_l451_be64301109_1._value if not local_t2p_l451_be64301109_1._state else local_t2p_l451_be64301109_1.get()
        local_t2p_l452_bb5b1c697e_2 = local_t2p_l452_bb5b1c697e_2._value if not local_t2p_l452_bb5b1c697e_2._state else local_t2p_l452_bb5b1c697e_2.get()
        local_t2p_l453_89415d9cf4_3 = local_t2p_l453_89415d9cf4_3._value if not local_t2p_l453_89415d9cf4_3._state else local_t2p_l453_89415d9cf4_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ad0b95bca7, unit_a28d0c353178, unit_acda9812ac6f
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ad0b95bca7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_e as unit_acda9812ac6f
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ad0b95bca7 = True
    try:
        value_5 = local_t2p_l453_89415d9cf4_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "symbol1_4517", "symbol1", False, True)
        value_7 = local_t2p_l453_89415d9cf4_3
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_7, "symbol2_4526", "symbol2", False, True)
        value_9 = local_t2p_l453_89415d9cf4_3
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_9, "flag1_4535", "flag1", False, True)
        value_11 = local_t2p_l453_89415d9cf4_3
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_11, "flag2_4542", "flag2", False, True)
        value_13 = local_t2p_l453_89415d9cf4_3
        value_14 = local_t2p_l450_ac16e4845a_0
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l451_be64301109_1
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l452_bb5b1c697e_2
        value_19 = _Cell(value_18)
        def value_20(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__2457b1abde(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_21 = capture0._value if not capture0._state else capture0.get()
                value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                value_23 = _Cell(value_22)
                value_24 = capture1._value if not capture1._state else capture1.get()
                value_25 = _Cell(value_24)
                value_26 = capture2._value if not capture2._state else capture2.get()
                value_27 = _Cell(value_26)
                return value_20(value_23, value_25, value_27)
            return _Function(unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__2457b1abde, invoke, clone, state._function_code(unit_acda9812ac6f.fn_vendor_loader_src_config_isolate_ts_t2p__2457b1abde), (state, capture0, capture1, capture2,))
        value_28 = value_20(value_15, value_17, value_19)
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_28, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__37ae1a95b6 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__37ae1a95b6(state, local_t2p_l522_60f1e343f3_0, local_t2p_l523_dc52ff6926_1, local_t2p_l524_fe15ee999e_2, local_t2p_l525_a3d70e171d_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__37ae1a95b6"
    if not _by_value:
        local_t2p_l522_60f1e343f3_0 = local_t2p_l522_60f1e343f3_0._value if not local_t2p_l522_60f1e343f3_0._state else local_t2p_l522_60f1e343f3_0.get()
        local_t2p_l523_dc52ff6926_1 = local_t2p_l523_dc52ff6926_1._value if not local_t2p_l523_dc52ff6926_1._state else local_t2p_l523_dc52ff6926_1.get()
        local_t2p_l524_fe15ee999e_2 = local_t2p_l524_fe15ee999e_2._value if not local_t2p_l524_fe15ee999e_2._state else local_t2p_l524_fe15ee999e_2.get()
        local_t2p_l525_a3d70e171d_3 = local_t2p_l525_a3d70e171d_3._value if not local_t2p_l525_a3d70e171d_3._state else local_t2p_l525_a3d70e171d_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__37ae1a95b6, unit_3d0c4d3b503e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d7066306e858, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__37ae1a95b6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_6 as unit_d7066306e858
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__37ae1a95b6 = True
    try:
        value_5 = local_t2p_l525_a3d70e171d_3
        value_6 = local_t2p_l525_a3d70e171d_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "entry_2917", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "ctx", True)
        value_9 = local_t2p_l525_a3d70e171d_3
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_9, "delim_3468", True)
        value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_8, value_10, True)
        value_12 = local_t2p_l525_a3d70e171d_3
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_12, "fiber_3736", True)
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "ctx", True)
        value_15 = local_t2p_l525_a3d70e171d_3
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_15, "delim_3468", True)
        value_17 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_14, value_16, True)
        value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_11, value_17, True)
        value_19 = not (value_18)
        value_20 = value_19
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_21, True)
        value_23 = local_t2p_l525_a3d70e171d_3
        value_24 = local_t2p_l522_60f1e343f3_0
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l523_dc52ff6926_1
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l524_fe15ee999e_2
        value_29 = _Cell(value_28)
        def value_30(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__b0515f43be(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_31 = capture0._value if not capture0._state else capture0.get()
                value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                value_33 = _Cell(value_32)
                value_34 = capture1._value if not capture1._state else capture1.get()
                value_35 = _Cell(value_34)
                value_36 = capture2._value if not capture2._state else capture2.get()
                value_37 = _Cell(value_36)
                return value_30(value_33, value_35, value_37)
            return _Function(unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__b0515f43be, invoke, clone, state._function_code(unit_d7066306e858.fn_vendor_loader_src_config_isolate_ts_t2p__b0515f43be), (state, capture0, capture1, capture2,))
        value_38 = value_30(value_25, value_27, value_29)
        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_38, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__7fd39d7633 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__7fd39d7633(state, local_t2p_l600_fe6a3b0fe8_0, local_t2p_l601_17bd24895f_1, local_t2p_l602_35ad8f350d_2, local_t2p_l603_659002e41b_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__7fd39d7633"
    if not _by_value:
        local_t2p_l600_fe6a3b0fe8_0 = local_t2p_l600_fe6a3b0fe8_0._value if not local_t2p_l600_fe6a3b0fe8_0._state else local_t2p_l600_fe6a3b0fe8_0.get()
        local_t2p_l601_17bd24895f_1 = local_t2p_l601_17bd24895f_1._value if not local_t2p_l601_17bd24895f_1._state else local_t2p_l601_17bd24895f_1.get()
        local_t2p_l602_35ad8f350d_2 = local_t2p_l602_35ad8f350d_2._value if not local_t2p_l602_35ad8f350d_2._state else local_t2p_l602_35ad8f350d_2.get()
        local_t2p_l603_659002e41b_3 = local_t2p_l603_659002e41b_3._value if not local_t2p_l603_659002e41b_3._state else local_t2p_l603_659002e41b_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7fd39d7633, unit_1fbbf905b949, unit_a28d0c353178, unit_dde71f1f5d0a
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7fd39d7633:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_7 as unit_1fbbf905b949
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_9 as unit_dde71f1f5d0a
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__7fd39d7633 = True
    try:
        value_5 = local_t2p_l603_659002e41b_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_5, True)
        if value_6:
            value_7 = local_t2p_l603_659002e41b_3
            value_8 = local_t2p_l600_fe6a3b0fe8_0
            value_9 = _Cell(value_8)
            value_10 = local_t2p_l601_17bd24895f_1
            value_11 = _Cell(value_10)
            value_12 = local_t2p_l602_35ad8f350d_2
            value_13 = _Cell(value_12)
            def value_14(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__88372633b5(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_15 = capture0._value if not capture0._state else capture0.get()
                    value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                    value_17 = _Cell(value_16)
                    value_18 = capture1._value if not capture1._state else capture1.get()
                    value_19 = _Cell(value_18)
                    value_20 = capture2._value if not capture2._state else capture2.get()
                    value_21 = _Cell(value_20)
                    return value_14(value_17, value_19, value_21)
                return _Function(unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__88372633b5, invoke, clone, state._function_code(unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__88372633b5), (state, capture0, capture1, capture2,))
            value_22 = value_14(value_9, value_11, value_13)
            value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_22, True)
        else:
            value_24 = local_t2p_l603_659002e41b_3
            value_25 = local_t2p_l600_fe6a3b0fe8_0
            value_26 = _Cell(value_25)
            value_27 = local_t2p_l601_17bd24895f_1
            value_28 = _Cell(value_27)
            value_29 = local_t2p_l602_35ad8f350d_2
            value_30 = _Cell(value_29)
            def value_31(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__16e2eed0d8(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_32 = capture0._value if not capture0._state else capture0.get()
                    value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                    value_34 = _Cell(value_33)
                    value_35 = capture1._value if not capture1._state else capture1.get()
                    value_36 = _Cell(value_35)
                    value_37 = capture2._value if not capture2._state else capture2.get()
                    value_38 = _Cell(value_37)
                    return value_31(value_34, value_36, value_38)
                return _Function(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__16e2eed0d8, invoke, clone, state._function_code(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__16e2eed0d8), (state, capture0, capture1, capture2,))
            value_39 = value_31(value_26, value_28, value_30)
            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_24, value_39, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__476e5fe291 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__476e5fe291(state, local_t2p_l604_5c73495b6a_0, local_t2p_l605_f3210bc4db_1, local_t2p_l606_548bfca67e_2, local_t2p_l607_d1388aeabe_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__476e5fe291"
    if not _by_value:
        local_t2p_l604_5c73495b6a_0 = local_t2p_l604_5c73495b6a_0._value if not local_t2p_l604_5c73495b6a_0._state else local_t2p_l604_5c73495b6a_0.get()
        local_t2p_l605_f3210bc4db_1 = local_t2p_l605_f3210bc4db_1._value if not local_t2p_l605_f3210bc4db_1._state else local_t2p_l605_f3210bc4db_1.get()
        local_t2p_l606_548bfca67e_2 = local_t2p_l606_548bfca67e_2._value if not local_t2p_l606_548bfca67e_2._state else local_t2p_l606_548bfca67e_2.get()
        local_t2p_l607_d1388aeabe_3 = local_t2p_l607_d1388aeabe_3._value if not local_t2p_l607_d1388aeabe_3._state else local_t2p_l607_d1388aeabe_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__476e5fe291, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__476e5fe291:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__476e5fe291 = True
    try:
        value_5 = local_t2p_l607_d1388aeabe_3
        value_6 = local_t2p_l607_d1388aeabe_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_5, value_7, "", True)
        value_9 = local_t2p_l607_d1388aeabe_3
        value_10 = local_t2p_l604_5c73495b6a_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l605_f3210bc4db_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l606_548bfca67e_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return fn_vendor_loader_src_config_isolate_ts_t2p__7fd39d7633(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(fn_vendor_loader_src_config_isolate_ts_t2p__7fd39d7633, invoke, clone, state._function_code(fn_vendor_loader_src_config_isolate_ts_t2p__7fd39d7633), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__1e14cf3261 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__1e14cf3261(state, local_t2p_l762_958dc011ef_0, local_t2p_l763_8a8c0ae1d2_1, local_t2p_l764_cc48d4c60a_2, local_t2p_l765_375e29e749_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__1e14cf3261"
    if not _by_value:
        local_t2p_l762_958dc011ef_0 = local_t2p_l762_958dc011ef_0._value if not local_t2p_l762_958dc011ef_0._state else local_t2p_l762_958dc011ef_0.get()
        local_t2p_l763_8a8c0ae1d2_1 = local_t2p_l763_8a8c0ae1d2_1._value if not local_t2p_l763_8a8c0ae1d2_1._state else local_t2p_l763_8a8c0ae1d2_1.get()
        local_t2p_l764_cc48d4c60a_2 = local_t2p_l764_cc48d4c60a_2._value if not local_t2p_l764_cc48d4c60a_2._state else local_t2p_l764_cc48d4c60a_2.get()
        local_t2p_l765_375e29e749_3 = local_t2p_l765_375e29e749_3._value if not local_t2p_l765_375e29e749_3._state else local_t2p_l765_375e29e749_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__1e14cf3261, unit_a28d0c353178, unit_ea9546d6fc02
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__1e14cf3261:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__1e14cf3261 = True
    try:
        value_5 = local_t2p_l765_375e29e749_3
        value_6 = local_t2p_l765_375e29e749_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, "next_2924", value_7, True)
        value_9 = local_t2p_l765_375e29e749_3
        value_10 = local_t2p_l762_958dc011ef_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l763_8a8c0ae1d2_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l764_cc48d4c60a_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__97f6fc5a52(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__97f6fc5a52, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__97f6fc5a52), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__9c65a5b756 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__9c65a5b756(state, local_t2p_l770_844ab64cac_0, local_t2p_l771_ef86241590_1, local_t2p_l772_01e028b4d2_2, local_t2p_l773_25a2d54c13_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__9c65a5b756"
    if not _by_value:
        local_t2p_l770_844ab64cac_0 = local_t2p_l770_844ab64cac_0._value if not local_t2p_l770_844ab64cac_0._state else local_t2p_l770_844ab64cac_0.get()
        local_t2p_l771_ef86241590_1 = local_t2p_l771_ef86241590_1._value if not local_t2p_l771_ef86241590_1._state else local_t2p_l771_ef86241590_1.get()
        local_t2p_l772_01e028b4d2_2 = local_t2p_l772_01e028b4d2_2._value if not local_t2p_l772_01e028b4d2_2._state else local_t2p_l772_01e028b4d2_2.get()
        local_t2p_l773_25a2d54c13_3 = local_t2p_l773_25a2d54c13_3._value if not local_t2p_l773_25a2d54c13_3._state else local_t2p_l773_25a2d54c13_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9c65a5b756, unit_22d61b347086, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9c65a5b756:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_f as unit_22d61b347086
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9c65a5b756 = True
    try:
        value_5 = local_t2p_l773_25a2d54c13_3
        value_6 = local_t2p_l773_25a2d54c13_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, "entry_2917", value_7, True)
        value_9 = local_t2p_l773_25a2d54c13_3
        value_10 = local_t2p_l770_844ab64cac_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l771_ef86241590_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l772_01e028b4d2_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__09a5604d49(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__09a5604d49, invoke, clone, state._function_code(unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__09a5604d49), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_Real_b614cabaff = False
def fn_vendor_loader_src_config_isolate_ts_Real_b614cabaff(state):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_Real_b614cabaff"
    global _linked_fn_vendor_loader_src_config_isolate_ts_Real_b614cabaff, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_isolate_ts_Real_b614cabaff:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_isolate_ts_Real_b614cabaff = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Realm", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
