# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_isolate_ts_t2p__66cd86da47 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__66cd86da47(state, local_t2p_l167_539316a31d_0, local_t2p_l168_b0cb593167_1, local_t2p_l169_cfb1510321_2, local_t2p_l170_ee05324780_3, local_t2p_l171_a234491217_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__66cd86da47"
    if not _by_value:
        local_t2p_l167_539316a31d_0 = local_t2p_l167_539316a31d_0._value if not local_t2p_l167_539316a31d_0._state else local_t2p_l167_539316a31d_0.get()
        local_t2p_l168_b0cb593167_1 = local_t2p_l168_b0cb593167_1._value if not local_t2p_l168_b0cb593167_1._state else local_t2p_l168_b0cb593167_1.get()
        local_t2p_l169_cfb1510321_2 = local_t2p_l169_cfb1510321_2._value if not local_t2p_l169_cfb1510321_2._state else local_t2p_l169_cfb1510321_2.get()
        local_t2p_l170_ee05324780_3 = local_t2p_l170_ee05324780_3._value if not local_t2p_l170_ee05324780_3._state else local_t2p_l170_ee05324780_3.get()
        local_t2p_l171_a234491217_4 = local_t2p_l171_a234491217_4._value if not local_t2p_l171_a234491217_4._state else local_t2p_l171_a234491217_4.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__66cd86da47, unit_51fda80c043a, unit_d79bc5f7d0bd, unit_dde71f1f5d0a
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__66cd86da47:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_9 as unit_dde71f1f5d0a
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__66cd86da47 = True
    try:
        value_6 = local_t2p_l167_539316a31d_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l169_cfb1510321_2
        value_9 = local_t2p_l168_b0cb593167_1
        value_10 = local_t2p_l170_ee05324780_3
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
        value_12 = local_t2p_l171_a234491217_4
        value_13 = unit_dde71f1f5d0a.fn_vendor_loader_src_config_isolate_ts_t2p__6cdc3a8d54(state, value_7, value_8, value_9, value_11, value_12, True)
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__816fc4e6de = False
def fn_vendor_loader_src_config_isolate_ts_t2p__816fc4e6de(state, local_t2p_l345_3f7dd99a61_0, local_t2p_l346_6915abd1f2_1, local_t2p_l347_8684e3be51_2, local_t2p_l348_5ae7dcd2e8_3, local_t2p_l349_5e2d6d5316_4, local_t2p_l350_8dda48208b_5, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__816fc4e6de"
    if not _by_value:
        local_t2p_l345_3f7dd99a61_0 = local_t2p_l345_3f7dd99a61_0._value if not local_t2p_l345_3f7dd99a61_0._state else local_t2p_l345_3f7dd99a61_0.get()
        local_t2p_l346_6915abd1f2_1 = local_t2p_l346_6915abd1f2_1._value if not local_t2p_l346_6915abd1f2_1._state else local_t2p_l346_6915abd1f2_1.get()
        local_t2p_l347_8684e3be51_2 = local_t2p_l347_8684e3be51_2._value if not local_t2p_l347_8684e3be51_2._state else local_t2p_l347_8684e3be51_2.get()
        local_t2p_l348_5ae7dcd2e8_3 = local_t2p_l348_5ae7dcd2e8_3._value if not local_t2p_l348_5ae7dcd2e8_3._state else local_t2p_l348_5ae7dcd2e8_3.get()
        local_t2p_l350_8dda48208b_5 = local_t2p_l350_8dda48208b_5._value if not local_t2p_l350_8dda48208b_5._state else local_t2p_l350_8dda48208b_5.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__816fc4e6de, unit_22d61b347086, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__816fc4e6de:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_f as unit_22d61b347086
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__816fc4e6de = True
    try:
        value_7 = local_t2p_l345_3f7dd99a61_0
        value_8 = local_t2p_l346_6915abd1f2_1
        value_9 = local_t2p_l350_8dda48208b_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l347_8684e3be51_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l348_5ae7dcd2e8_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l350_8dda48208b_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l350_8dda48208b_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = unit_22d61b347086.fn_vendor_loader_src_config_isolate_ts_t2p__ea2ae10e2e(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__bc77dea6c8 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__bc77dea6c8(state, local_t2p_l470_0dc2b312c2_0, local_t2p_l471_c83676c4ec_1, local_t2p_l472_0e053d156a_2, local_t2p_l473_c953517ffb_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__bc77dea6c8"
    if not _by_value:
        local_t2p_l470_0dc2b312c2_0 = local_t2p_l470_0dc2b312c2_0._value if not local_t2p_l470_0dc2b312c2_0._state else local_t2p_l470_0dc2b312c2_0.get()
        local_t2p_l471_c83676c4ec_1 = local_t2p_l471_c83676c4ec_1._value if not local_t2p_l471_c83676c4ec_1._state else local_t2p_l471_c83676c4ec_1.get()
        local_t2p_l472_0e053d156a_2 = local_t2p_l472_0e053d156a_2._value if not local_t2p_l472_0e053d156a_2._state else local_t2p_l472_0e053d156a_2.get()
        local_t2p_l473_c953517ffb_3 = local_t2p_l473_c953517ffb_3._value if not local_t2p_l473_c953517ffb_3._state else local_t2p_l473_c953517ffb_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__bc77dea6c8, unit_1fbbf905b949, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__bc77dea6c8:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_7 as unit_1fbbf905b949
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__bc77dea6c8 = True
    try:
        value_5 = local_t2p_l473_c953517ffb_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "symbol1_4517", "symbol1", False, True)
        value_7 = local_t2p_l473_c953517ffb_3
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_7, "symbol2_4526", "symbol2", False, True)
        value_9 = local_t2p_l473_c953517ffb_3
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_9, "flag1_4535", "flag1", False, True)
        value_11 = local_t2p_l473_c953517ffb_3
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_11, "flag2_4542", "flag2", False, True)
        value_13 = local_t2p_l473_c953517ffb_3
        value_14 = local_t2p_l470_0dc2b312c2_0
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l471_c83676c4ec_1
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l472_0e053d156a_2
        value_19 = _Cell(value_18)
        def value_20(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__11f6feca27(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_21 = capture0._value if not capture0._state else capture0.get()
                value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                value_23 = _Cell(value_22)
                value_24 = capture1._value if not capture1._state else capture1.get()
                value_25 = _Cell(value_24)
                value_26 = capture2._value if not capture2._state else capture2.get()
                value_27 = _Cell(value_26)
                return value_20(value_23, value_25, value_27)
            return _Function(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__11f6feca27, invoke, clone, state._function_code(unit_1fbbf905b949.fn_vendor_loader_src_config_isolate_ts_t2p__11f6feca27), (state, capture0, capture1, capture2,))
        value_28 = value_20(value_15, value_17, value_19)
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_28, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__94c5c53b88 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__94c5c53b88(state, local_t2p_l498_469f77a78e_0, local_t2p_l499_e1383f4d52_1, local_t2p_l500_93817ce5d7_2, local_t2p_l501_1fb8749e80_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__94c5c53b88"
    if not _by_value:
        local_t2p_l498_469f77a78e_0 = local_t2p_l498_469f77a78e_0._value if not local_t2p_l498_469f77a78e_0._state else local_t2p_l498_469f77a78e_0.get()
        local_t2p_l499_e1383f4d52_1 = local_t2p_l499_e1383f4d52_1._value if not local_t2p_l499_e1383f4d52_1._state else local_t2p_l499_e1383f4d52_1.get()
        local_t2p_l500_93817ce5d7_2 = local_t2p_l500_93817ce5d7_2._value if not local_t2p_l500_93817ce5d7_2._state else local_t2p_l500_93817ce5d7_2.get()
        local_t2p_l501_1fb8749e80_3 = local_t2p_l501_1fb8749e80_3._value if not local_t2p_l501_1fb8749e80_3._state else local_t2p_l501_1fb8749e80_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__94c5c53b88, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8708833b1cd3, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_ea9546d6fc02
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__94c5c53b88:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__94c5c53b88 = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l502_99e128b1e4_5 = value_5
        value_7 = local_t2p_l502_99e128b1e4_5
        value_8 = "setPrototypeOf"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l503_ed16e6bea3_10 = value_10
        value_12 = local_t2p_l502_99e128b1e4_5
        value_13 = local_t2p_l503_ed16e6bea3_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l504_6040cb87d3_14 = value_14
        value_16 = local_t2p_l504_6040cb87d3_14
        value_17 = local_t2p_l502_99e128b1e4_5
        value_18 = local_t2p_l503_ed16e6bea3_10
        value_19 = local_t2p_l501_1fb8749e80_3
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_19, "entry_2917", True)
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "ctx", True)
        value_22 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_22, "Context", "Context", True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "intercept", True)
        value_25 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_21, value_24, True)
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l501_1fb8749e80_3
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_27, "entry_2917", True)
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "parent", True)
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "ctx", True)
        value_31 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_31 = value_31._value if not value_31._state else value_31.get()
        value_32 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_31, "Context", "Context", True)
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "intercept", True)
        value_34 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_30, value_33, True)
        value_35 = _Cell(value_34)
        value_36 = _Vector([value_26, value_35], 2)
        local_t2p_l505_c54c4e8bce_36 = _Cell(value_36)
        value_38 = local_t2p_l505_c54c4e8bce_36
        value_39 = value_38
        value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_39, True)
        value_41 = value_40
        value_42 = local_t2p_l501_1fb8749e80_3
        value_43 = local_t2p_l498_469f77a78e_0
        value_44 = _Cell(value_43)
        value_45 = local_t2p_l499_e1383f4d52_1
        value_46 = _Cell(value_45)
        value_47 = local_t2p_l500_93817ce5d7_2
        value_48 = _Cell(value_47)
        def value_49(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__7193a5bdd5(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_50 = capture0._value if not capture0._state else capture0.get()
                value_51 = _storage._copy_e18b50ad06c684(value_50, True)
                value_52 = _Cell(value_51)
                value_53 = capture1._value if not capture1._state else capture1.get()
                value_54 = _Cell(value_53)
                value_55 = capture2._value if not capture2._state else capture2.get()
                value_56 = _Cell(value_55)
                return value_49(value_52, value_54, value_56)
            return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__7193a5bdd5, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__7193a5bdd5), (state, capture0, capture1, capture2,))
        value_57 = value_49(value_44, value_46, value_48)
        value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_42, value_57, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__b0515f43be = False
def fn_vendor_loader_src_config_isolate_ts_t2p__b0515f43be(state, local_t2p_l518_0660c091ee_0, local_t2p_l519_8cffd8b1b1_1, local_t2p_l520_24a0ed1c81_2, local_t2p_l521_fb7dbd9e24_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__b0515f43be"
    if not _by_value:
        local_t2p_l518_0660c091ee_0 = local_t2p_l518_0660c091ee_0._value if not local_t2p_l518_0660c091ee_0._state else local_t2p_l518_0660c091ee_0.get()
        local_t2p_l519_8cffd8b1b1_1 = local_t2p_l519_8cffd8b1b1_1._value if not local_t2p_l519_8cffd8b1b1_1._state else local_t2p_l519_8cffd8b1b1_1.get()
        local_t2p_l520_24a0ed1c81_2 = local_t2p_l520_24a0ed1c81_2._value if not local_t2p_l520_24a0ed1c81_2._state else local_t2p_l520_24a0ed1c81_2.get()
        local_t2p_l521_fb7dbd9e24_3 = local_t2p_l521_fb7dbd9e24_3._value if not local_t2p_l521_fb7dbd9e24_3._state else local_t2p_l521_fb7dbd9e24_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b0515f43be, unit_a28d0c353178, unit_a3f5c78ce292, unit_dbe011b8fed4, unit_ea9546d6fc02
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b0515f43be:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_b as unit_dbe011b8fed4
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__b0515f43be = True
    try:
        value_5 = local_t2p_l521_fb7dbd9e24_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        if value_7:
            value_8 = local_t2p_l521_fb7dbd9e24_3
            value_9 = local_t2p_l518_0660c091ee_0
            value_10 = _Cell(value_9)
            value_11 = local_t2p_l519_8cffd8b1b1_1
            value_12 = _Cell(value_11)
            value_13 = local_t2p_l520_24a0ed1c81_2
            value_14 = _Cell(value_13)
            def value_15(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__19a8ea99db(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_16 = capture0._value if not capture0._state else capture0.get()
                    value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                    value_18 = _Cell(value_17)
                    value_19 = capture1._value if not capture1._state else capture1.get()
                    value_20 = _Cell(value_19)
                    value_21 = capture2._value if not capture2._state else capture2.get()
                    value_22 = _Cell(value_21)
                    return value_15(value_18, value_20, value_22)
                return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__19a8ea99db, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__19a8ea99db), (state, capture0, capture1, capture2,))
            value_23 = value_15(value_10, value_12, value_14)
            value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_23, True)
        else:
            value_25 = local_t2p_l521_fb7dbd9e24_3
            value_26 = local_t2p_l518_0660c091ee_0
            value_27 = _Cell(value_26)
            value_28 = local_t2p_l519_8cffd8b1b1_1
            value_29 = _Cell(value_28)
            value_30 = local_t2p_l520_24a0ed1c81_2
            value_31 = _Cell(value_30)
            def value_32(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__7fd39d7633(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_33 = capture0._value if not capture0._state else capture0.get()
                    value_34 = _storage._copy_e18b50ad06c684(value_33, True)
                    value_35 = _Cell(value_34)
                    value_36 = capture1._value if not capture1._state else capture1.get()
                    value_37 = _Cell(value_36)
                    value_38 = capture2._value if not capture2._state else capture2.get()
                    value_39 = _Cell(value_38)
                    return value_32(value_35, value_37, value_39)
                return _Function(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__7fd39d7633, invoke, clone, state._function_code(unit_dbe011b8fed4.fn_vendor_loader_src_config_isolate_ts_t2p__7fd39d7633), (state, capture0, capture1, capture2,))
            value_40 = value_32(value_27, value_29, value_31)
            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_40, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__22f5306277 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__22f5306277(state, local_t2p_l613_d8b1291d46_0, local_t2p_l614_a15f3c9119_1, local_t2p_l615_35d3ad9da5_2, local_t2p_l616_95e6760c10_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__22f5306277"
    if not _by_value:
        local_t2p_l613_d8b1291d46_0 = local_t2p_l613_d8b1291d46_0._value if not local_t2p_l613_d8b1291d46_0._state else local_t2p_l613_d8b1291d46_0.get()
        local_t2p_l614_a15f3c9119_1 = local_t2p_l614_a15f3c9119_1._value if not local_t2p_l614_a15f3c9119_1._state else local_t2p_l614_a15f3c9119_1.get()
        local_t2p_l615_35d3ad9da5_2 = local_t2p_l615_35d3ad9da5_2._value if not local_t2p_l615_35d3ad9da5_2._state else local_t2p_l615_35d3ad9da5_2.get()
        local_t2p_l616_95e6760c10_3 = local_t2p_l616_95e6760c10_3._value if not local_t2p_l616_95e6760c10_3._state else local_t2p_l616_95e6760c10_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__22f5306277, unit_4e9905632483, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__22f5306277:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_4 as unit_4e9905632483
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__22f5306277 = True
    try:
        value_5 = local_t2p_l616_95e6760c10_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "symbol_3589", "symbol", False, True)
        value_7 = local_t2p_l616_95e6760c10_3
        value_8 = local_t2p_l613_d8b1291d46_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l614_a15f3c9119_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l615_35d3ad9da5_2
        value_13 = _Cell(value_12)
        def value_14(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__84bb5db70e(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                value_17 = _Cell(value_16)
                value_18 = capture1._value if not capture1._state else capture1.get()
                value_19 = _Cell(value_18)
                value_20 = capture2._value if not capture2._state else capture2.get()
                value_21 = _Cell(value_20)
                return value_14(value_17, value_19, value_21)
            return _Function(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__84bb5db70e, invoke, clone, state._function_code(unit_4e9905632483.fn_vendor_loader_src_config_isolate_ts_t2p__84bb5db70e), (state, capture0, capture1, capture2,))
        value_22 = value_14(value_9, value_11, value_13)
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_22, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__ad5edb256e = False
def fn_vendor_loader_src_config_isolate_ts_t2p__ad5edb256e(state, local_t2p_l674_d1ce2788bf_0, local_t2p_l675_4094721b58_1, local_t2p_l676_0cbaeab165_2, local_t2p_l677_94601467aa_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__ad5edb256e"
    if not _by_value:
        local_t2p_l674_d1ce2788bf_0 = local_t2p_l674_d1ce2788bf_0._value if not local_t2p_l674_d1ce2788bf_0._state else local_t2p_l674_d1ce2788bf_0.get()
        local_t2p_l675_4094721b58_1 = local_t2p_l675_4094721b58_1._value if not local_t2p_l675_4094721b58_1._state else local_t2p_l675_4094721b58_1.get()
        local_t2p_l676_0cbaeab165_2 = local_t2p_l676_0cbaeab165_2._value if not local_t2p_l676_0cbaeab165_2._state else local_t2p_l676_0cbaeab165_2.get()
        local_t2p_l677_94601467aa_3 = local_t2p_l677_94601467aa_3._value if not local_t2p_l677_94601467aa_3._state else local_t2p_l677_94601467aa_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ad5edb256e, unit_232313f05355, unit_a28d0c353178, unit_ac2a4879f67a, unit_ea9546d6fc02
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ad5edb256e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__ad5edb256e = True
    try:
        value_5 = local_t2p_l677_94601467aa_3
        value_6 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l678_6c87c6a3ff_6 = value_6
        value_8 = local_t2p_l678_6c87c6a3ff_6
        value_9 = local_t2p_l677_94601467aa_3
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_9, "newMap_2985", True)
        value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_8, value_10, True)
        value_12 = local_t2p_l678_6c87c6a3ff_6
        value_13 = local_t2p_l675_4094721b58_1
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13, True)
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_12, value_14, True)
        value_16 = local_t2p_l678_6c87c6a3ff_6
        value_17 = value_16
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_17, True)
        value_19 = local_t2p_l677_94601467aa_3
        value_20 = local_t2p_l674_d1ce2788bf_0
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l675_4094721b58_1
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l676_0cbaeab165_2
        value_25 = _Cell(value_24)
        def value_26(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__021f89ac51(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_27 = capture0._value if not capture0._state else capture0.get()
                value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                value_29 = _Cell(value_28)
                value_30 = capture1._value if not capture1._state else capture1.get()
                value_31 = _Cell(value_30)
                value_32 = capture2._value if not capture2._state else capture2.get()
                value_33 = _Cell(value_32)
                return value_26(value_29, value_31, value_33)
            return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__021f89ac51, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__021f89ac51), (state, capture0, capture1, capture2,))
        value_34 = value_26(value_21, value_23, value_25)
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_34, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__9f543dce91 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__9f543dce91(state, local_t2p_l727_e2574c6b2b_0, local_t2p_l728_caa1846780_1, local_t2p_l729_b24802e782_2, local_t2p_l730_a369769739_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__9f543dce91"
    if not _by_value:
        local_t2p_l727_e2574c6b2b_0 = local_t2p_l727_e2574c6b2b_0._value if not local_t2p_l727_e2574c6b2b_0._state else local_t2p_l727_e2574c6b2b_0.get()
        local_t2p_l728_caa1846780_1 = local_t2p_l728_caa1846780_1._value if not local_t2p_l728_caa1846780_1._state else local_t2p_l728_caa1846780_1.get()
        local_t2p_l729_b24802e782_2 = local_t2p_l729_b24802e782_2._value if not local_t2p_l729_b24802e782_2._state else local_t2p_l729_b24802e782_2.get()
        local_t2p_l730_a369769739_3 = local_t2p_l730_a369769739_3._value if not local_t2p_l730_a369769739_3._state else local_t2p_l730_a369769739_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9f543dce91, unit_a28d0c353178, unit_d991cce2623a
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9f543dce91:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_1 as unit_d991cce2623a
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__9f543dce91 = True
    try:
        value_5 = local_t2p_l730_a369769739_3
        value_6 = local_t2p_l730_a369769739_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_5, value_7, "", True)
        value_9 = local_t2p_l730_a369769739_3
        value_10 = local_t2p_l727_e2574c6b2b_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l728_caa1846780_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l729_b24802e782_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__d568c46de3(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__d568c46de3, invoke, clone, state._function_code(unit_d991cce2623a.fn_vendor_loader_src_config_isolate_ts_t2p__d568c46de3), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__e83bc60057 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__e83bc60057(state, local_t2p_l750_a99328a5cb_0, local_t2p_l751_0ff01b33b6_1, local_t2p_l752_f592c34038_2, local_t2p_l753_373fe7cb50_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__e83bc60057"
    if not _by_value:
        local_t2p_l750_a99328a5cb_0 = local_t2p_l750_a99328a5cb_0._value if not local_t2p_l750_a99328a5cb_0._state else local_t2p_l750_a99328a5cb_0.get()
        local_t2p_l751_0ff01b33b6_1 = local_t2p_l751_0ff01b33b6_1._value if not local_t2p_l751_0ff01b33b6_1._state else local_t2p_l751_0ff01b33b6_1.get()
        local_t2p_l752_f592c34038_2 = local_t2p_l752_f592c34038_2._value if not local_t2p_l752_f592c34038_2._state else local_t2p_l752_f592c34038_2.get()
        local_t2p_l753_373fe7cb50_3 = local_t2p_l753_373fe7cb50_3._value if not local_t2p_l753_373fe7cb50_3._state else local_t2p_l753_373fe7cb50_3.get()
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__e83bc60057, unit_0855831083a6, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8708833b1cd3, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__e83bc60057:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_2 as unit_0855831083a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__e83bc60057 = True
    try:
        value_5 = local_t2p_l753_373fe7cb50_3
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l754_13cbea76dc_6 = value_6
        value_8 = local_t2p_l754_13cbea76dc_6
        value_9 = "create"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l755_ee96717f92_11 = value_11
        value_13 = local_t2p_l754_13cbea76dc_6
        value_14 = local_t2p_l755_ee96717f92_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l756_af3588b420_15 = value_15
        value_17 = local_t2p_l756_af3588b420_15
        value_18 = local_t2p_l754_13cbea76dc_6
        value_19 = local_t2p_l755_ee96717f92_11
        value_20 = local_t2p_l753_373fe7cb50_3
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_20, "entry_2917", True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "parent", True)
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "ctx", True)
        value_24 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_24 = value_24._value if not value_24._state else value_24.get()
        value_25 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_24, "Context", "Context", True)
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "isolate", True)
        value_27 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_23, value_26, True)
        value_28 = _Cell(value_27)
        value_29 = _Vector([value_28], 1)
        local_t2p_l757_7ae637eae5_29 = _Cell(value_29)
        value_31 = local_t2p_l757_7ae637eae5_29
        value_32 = value_31
        value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_32, True)
        value_34 = value_33
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_34, True)
        value_36 = local_t2p_l753_373fe7cb50_3
        value_37 = local_t2p_l750_a99328a5cb_0
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l751_0ff01b33b6_1
        value_40 = _Cell(value_39)
        value_41 = local_t2p_l752_f592c34038_2
        value_42 = _Cell(value_41)
        def value_43(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__981d809fcc(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_44 = capture0._value if not capture0._state else capture0.get()
                value_45 = _storage._copy_e18b50ad06c684(value_44, True)
                value_46 = _Cell(value_45)
                value_47 = capture1._value if not capture1._state else capture1.get()
                value_48 = _Cell(value_47)
                value_49 = capture2._value if not capture2._state else capture2.get()
                value_50 = _Cell(value_49)
                return value_43(value_46, value_48, value_50)
            return _Function(unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__981d809fcc, invoke, clone, state._function_code(unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__981d809fcc), (state, capture0, capture1, capture2,))
        value_51 = value_43(value_38, value_40, value_42)
        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_36, value_51, True)
        return None
    except _Return as returned:
        return returned.value
