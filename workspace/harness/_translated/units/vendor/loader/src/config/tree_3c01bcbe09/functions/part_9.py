# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_ccc68f14a8 = False
def fn_vendor_loader_src_config_tree_ts_t2p_mod_ccc68f14a8(state):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_mod_ccc68f14a8"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_ccc68f14a8, unit_8708833b1cd3
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_ccc68f14a8:
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_ccc68f14a8 = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_26c5255330 = False
def fn_vendor_loader_src_config_tree_ts_t2p_mod_26c5255330(state):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_mod_26c5255330"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_26c5255330, unit_18fc1bd940ca
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_26c5255330:
        from harness._translated.units.vendor.loader.src import resolve_f377b9ae8f as unit_18fc1bd940ca
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_26c5255330 = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_resolve_ts_t2p_module__b8311084c8
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_0c053330d1 = False
def fn_vendor_loader_src_config_tree_ts_t2p_cal_0c053330d1(state, local_t2p_l256_f6bd75e590_0, local_t2p_l257_5f50f1db47_1, local_t2p_l258_e93f55970c_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_cal_0c053330d1"
    if not _by_value:
        local_t2p_l256_f6bd75e590_0 = local_t2p_l256_f6bd75e590_0._value if not local_t2p_l256_f6bd75e590_0._state else local_t2p_l256_f6bd75e590_0.get()
        local_t2p_l257_5f50f1db47_1 = local_t2p_l257_5f50f1db47_1._value if not local_t2p_l257_5f50f1db47_1._state else local_t2p_l257_5f50f1db47_1.get()
        local_t2p_l258_e93f55970c_2 = local_t2p_l258_e93f55970c_2._value if not local_t2p_l258_e93f55970c_2._state else local_t2p_l258_e93f55970c_2.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_0c053330d1, unit_4ff413ae5149, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_0c053330d1:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_d as unit_4ff413ae5149
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_0c053330d1 = True
    try:
        value_4 = local_t2p_l256_f6bd75e590_0
        value_5 = local_t2p_l257_5f50f1db47_1
        value_6 = local_t2p_l258_e93f55970c_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_met_931dc6cdef(state, value_4, value_5, value_7, True)
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7d1e42ebf1 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_7d1e42ebf1(state, local_t2p_l288_8122bdc4d3_0, local_t2p_l289_4cb4af9464_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_7d1e42ebf1"
    if not _by_value:
        local_t2p_l288_8122bdc4d3_0 = local_t2p_l288_8122bdc4d3_0._value if not local_t2p_l288_8122bdc4d3_0._state else local_t2p_l288_8122bdc4d3_0.get()
        local_t2p_l289_4cb4af9464_1 = local_t2p_l289_4cb4af9464_1._value if not local_t2p_l289_4cb4af9464_1._state else local_t2p_l289_4cb4af9464_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7d1e42ebf1, unit_1aaeea0ca1e1, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7d1e42ebf1:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7d1e42ebf1 = True
    try:
        value_3 = local_t2p_l289_4cb4af9464_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "group_5563", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "data", True)
        local_t2p_l290_3751000242_5 = value_5
        value_7 = local_t2p_l290_3751000242_5
        value_8 = "splice"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l291_5809a249c8_10 = value_10
        value_12 = local_t2p_l290_3751000242_5
        value_13 = local_t2p_l291_5809a249c8_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l292_88a9b18506_14 = value_14
        value_16 = local_t2p_l292_88a9b18506_14
        value_17 = local_t2p_l290_3751000242_5
        value_18 = local_t2p_l291_5809a249c8_10
        value_19 = local_t2p_l289_4cb4af9464_1
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_19, "position_5530", True)
        value_21 = _Cell(value_20)
        value_22 = 0.0
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_22,))
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l289_4cb4af9464_1
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_25, "options_5465", True)
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_21, value_24, value_27], 3)
        local_t2p_l293_f687b2b006_28 = _Cell(value_28)
        value_30 = local_t2p_l293_f687b2b006_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_31, True)
        value_33 = value_32
        value_34 = local_t2p_l289_4cb4af9464_1
        value_35 = local_t2p_l288_8122bdc4d3_0
        value_36 = _Cell(value_35)
        def value_37(capture0):
            def invoke(argument1):
                return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_a5c7e61938(state, capture0, _Cell(argument1))
            def clone():
                value_38 = capture0._value if not capture0._state else capture0.get()
                value_39 = _Cell(value_38)
                return value_37(value_39)
            return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_a5c7e61938, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_a5c7e61938), (state, capture0,))
        value_40 = value_37(value_36)
        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_34, value_40, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5b6b52328e = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_5b6b52328e(state, local_t2p_l332_2e8e5cea2c_0, local_t2p_l333_c4a0bbdee7_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_5b6b52328e"
    if not _by_value:
        local_t2p_l332_2e8e5cea2c_0 = local_t2p_l332_2e8e5cea2c_0._value if not local_t2p_l332_2e8e5cea2c_0._state else local_t2p_l332_2e8e5cea2c_0.get()
        local_t2p_l333_c4a0bbdee7_1 = local_t2p_l333_c4a0bbdee7_1._value if not local_t2p_l333_c4a0bbdee7_1._state else local_t2p_l333_c4a0bbdee7_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5b6b52328e, unit_1aaeea0ca1e1, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5b6b52328e:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5b6b52328e = True
    try:
        value_3 = local_t2p_l333_c4a0bbdee7_1
        value_4 = local_t2p_l333_c4a0bbdee7_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:5530:5549:parameterInput", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l333_c4a0bbdee7_1
        value_8 = local_t2p_l332_2e8e5cea2c_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_99c072989b(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_99c072989b, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_99c072989b), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c0729e3031 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_c0729e3031(state, local_t2p_l395_a63f6b0a08_0, local_t2p_l396_9ca710b6bd_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_c0729e3031"
    if not _by_value:
        local_t2p_l395_a63f6b0a08_0 = local_t2p_l395_a63f6b0a08_0._value if not local_t2p_l395_a63f6b0a08_0._state else local_t2p_l395_a63f6b0a08_0.get()
        local_t2p_l396_9ca710b6bd_1 = local_t2p_l396_9ca710b6bd_1._value if not local_t2p_l396_9ca710b6bd_1._state else local_t2p_l396_9ca710b6bd_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c0729e3031, unit_0562ff66fac8, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c0729e3031:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_7 as unit_0562ff66fac8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c0729e3031 = True
    try:
        value_3 = local_t2p_l396_9ca710b6bd_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "entry_6397", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "parent", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "tree", True)
        local_t2p_l397_42544d1d8d_6 = value_6
        value_8 = local_t2p_l397_42544d1d8d_6
        value_9 = "commit"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l398_6356d2a8f4_11 = value_11
        value_13 = local_t2p_l397_42544d1d8d_6
        value_14 = local_t2p_l398_6356d2a8f4_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l399_3667e9a70a_15 = value_15
        value_17 = local_t2p_l399_3667e9a70a_15
        value_18 = local_t2p_l397_42544d1d8d_6
        value_19 = local_t2p_l398_6356d2a8f4_11
        value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l400_502dc902b0_20 = value_20
        value_22 = local_t2p_l400_502dc902b0_20
        value_23 = local_t2p_l396_9ca710b6bd_1
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_23, "legacy_6464", True)
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "id", True)
        value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_22, "id", value_25, True)
        value_27 = local_t2p_l400_502dc902b0_20
        value_28 = local_t2p_l396_9ca710b6bd_1
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_28, "entry_6397", True)
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "parent", True)
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_27, "group", value_30, True)
        value_32 = local_t2p_l400_502dc902b0_20
        value_33 = local_t2p_l396_9ca710b6bd_1
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_33, "from_8045", True)
        value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_32, "from", value_34, True)
        value_36 = local_t2p_l400_502dc902b0_20
        value_37 = local_t2p_l396_9ca710b6bd_1
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_37, "entry_6397", True)
        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_38, "options", True)
        value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_36, "options", value_39, True)
        value_41 = local_t2p_l400_502dc902b0_20
        value_42 = local_t2p_l396_9ca710b6bd_1
        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_42, "legacy_6464", True)
        value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_41, "legacy", value_43, True)
        value_45 = local_t2p_l400_502dc902b0_20
        value_46 = value_45
        value_47 = _Cell(value_46)
        value_48 = _Vector([value_47], 1)
        local_t2p_l401_708029a851_48 = _Cell(value_48)
        value_50 = local_t2p_l401_708029a851_48
        value_51 = value_50
        value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_51, True)
        value_53 = value_52
        value_54 = local_t2p_l396_9ca710b6bd_1
        value_55 = local_t2p_l395_a63f6b0a08_0
        value_56 = _Cell(value_55)
        def value_57(capture0):
            def invoke(argument1):
                return unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_c639bdd040(state, capture0, _Cell(argument1))
            def clone():
                value_58 = capture0._value if not capture0._state else capture0.get()
                value_59 = _Cell(value_58)
                return value_57(value_59)
            return _Function(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_c639bdd040, invoke, clone, state._function_code(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_c639bdd040), (state, capture0,))
        value_60 = value_57(value_56)
        value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_54, value_60, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f190afd41f = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_f190afd41f(state, local_t2p_l611_023b6f0a0f_0, local_t2p_l612_762577214f_1, local_t2p_l613_d8b1291d46_2, local_t2p_l614_a15f3c9119_3, local_t2p_l615_35d3ad9da5_4, local_t2p_l616_95e6760c10_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_f190afd41f"
    if not _by_value:
        local_t2p_l611_023b6f0a0f_0 = local_t2p_l611_023b6f0a0f_0._value if not local_t2p_l611_023b6f0a0f_0._state else local_t2p_l611_023b6f0a0f_0.get()
        local_t2p_l612_762577214f_1 = local_t2p_l612_762577214f_1._value if not local_t2p_l612_762577214f_1._state else local_t2p_l612_762577214f_1.get()
        local_t2p_l613_d8b1291d46_2 = local_t2p_l613_d8b1291d46_2._value if not local_t2p_l613_d8b1291d46_2._state else local_t2p_l613_d8b1291d46_2.get()
        local_t2p_l614_a15f3c9119_3 = local_t2p_l614_a15f3c9119_3._value if not local_t2p_l614_a15f3c9119_3._state else local_t2p_l614_a15f3c9119_3.get()
        local_t2p_l615_35d3ad9da5_4 = local_t2p_l615_35d3ad9da5_4._value if not local_t2p_l615_35d3ad9da5_4._state else local_t2p_l615_35d3ad9da5_4.get()
        local_t2p_l616_95e6760c10_5 = local_t2p_l616_95e6760c10_5._value if not local_t2p_l616_95e6760c10_5._state else local_t2p_l616_95e6760c10_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f190afd41f, unit_3839177a7474, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f190afd41f:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_b as unit_3839177a7474
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f190afd41f = True
    try:
        value_7 = local_t2p_l616_95e6760c10_5
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_7, True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "ctx", True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "baseUrl", True)
        local_t2p_l617_d121c3d9aa_10 = value_10
        value_12 = local_t2p_l613_d8b1291d46_2
        value_13 = local_t2p_l617_d121c3d9aa_10
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_12, value_13, True)
        value_15 = local_t2p_l617_d121c3d9aa_10
        value_16 = value_15
        value_17 = value_16
        value_18 = local_t2p_l616_95e6760c10_5
        value_19 = local_t2p_l611_023b6f0a0f_0
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l612_762577214f_1
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l613_d8b1291d46_2
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l614_a15f3c9119_3
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l615_35d3ad9da5_4
        value_28 = _Cell(value_27)
        def value_29(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_10b23c38d8(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_30 = capture0._value if not capture0._state else capture0.get()
                value_31 = _storage._copy_e18b50ad06c684(value_30, True)
                value_32 = _Cell(value_31)
                value_33 = capture1._value if not capture1._state else capture1.get()
                value_34 = _Cell(value_33)
                value_35 = capture2._value if not capture2._state else capture2.get()
                value_36 = _Cell(value_35)
                value_37 = capture3._value if not capture3._state else capture3.get()
                value_38 = _Cell(value_37)
                value_39 = capture4._value if not capture4._state else capture4.get()
                value_40 = _Cell(value_39)
                return value_29(value_32, value_34, value_36, value_38, value_40)
            return _Function(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_10b23c38d8, invoke, clone, state._function_code(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_10b23c38d8), (state, capture0, capture1, capture2, capture3, capture4,))
        value_41 = value_29(value_20, value_22, value_24, value_26, value_28)
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_41, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7eef5a08f8 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_7eef5a08f8(state, local_t2p_l697_7c5a81d2ed_0, local_t2p_l698_842daee19c_1, local_t2p_l699_7be156771c_2, local_t2p_l700_7aaa304b72_3, local_t2p_l701_5f794eb7c4_4, local_t2p_l702_aeca9e656a_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_7eef5a08f8"
    if not _by_value:
        local_t2p_l697_7c5a81d2ed_0 = local_t2p_l697_7c5a81d2ed_0._value if not local_t2p_l697_7c5a81d2ed_0._state else local_t2p_l697_7c5a81d2ed_0.get()
        local_t2p_l698_842daee19c_1 = local_t2p_l698_842daee19c_1._value if not local_t2p_l698_842daee19c_1._state else local_t2p_l698_842daee19c_1.get()
        local_t2p_l699_7be156771c_2 = local_t2p_l699_7be156771c_2._value if not local_t2p_l699_7be156771c_2._state else local_t2p_l699_7be156771c_2.get()
        local_t2p_l700_7aaa304b72_3 = local_t2p_l700_7aaa304b72_3._value if not local_t2p_l700_7aaa304b72_3._state else local_t2p_l700_7aaa304b72_3.get()
        local_t2p_l701_5f794eb7c4_4 = local_t2p_l701_5f794eb7c4_4._value if not local_t2p_l701_5f794eb7c4_4._state else local_t2p_l701_5f794eb7c4_4.get()
        local_t2p_l702_aeca9e656a_5 = local_t2p_l702_aeca9e656a_5._value if not local_t2p_l702_aeca9e656a_5._state else local_t2p_l702_aeca9e656a_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7eef5a08f8, unit_1aaeea0ca1e1, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7eef5a08f8:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_e as unit_1aaeea0ca1e1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_7eef5a08f8 = True
    try:
        value_7 = local_t2p_l702_aeca9e656a_5
        value_8 = local_t2p_l702_aeca9e656a_5
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, "error_9637", True)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_9, True)
        value_11 = local_t2p_l702_aeca9e656a_5
        value_12 = local_t2p_l697_7c5a81d2ed_0
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l698_842daee19c_1
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l699_7be156771c_2
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l700_7aaa304b72_3
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l701_5f794eb7c4_4
        value_21 = _Cell(value_20)
        def value_22(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_da7f2033b7(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                value_26 = capture1._value if not capture1._state else capture1.get()
                value_27 = _Cell(value_26)
                value_28 = capture2._value if not capture2._state else capture2.get()
                value_29 = _Cell(value_28)
                value_30 = capture3._value if not capture3._state else capture3.get()
                value_31 = _Cell(value_30)
                value_32 = capture4._value if not capture4._state else capture4.get()
                value_33 = _Cell(value_32)
                return value_22(value_25, value_27, value_29, value_31, value_33)
            return _Function(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_da7f2033b7, invoke, clone, state._function_code(unit_1aaeea0ca1e1.fn_vendor_loader_src_config_tree_ts_t2p_asy_da7f2033b7), (state, capture0, capture1, capture2, capture3, capture4,))
        value_34 = value_22(value_13, value_15, value_17, value_19, value_21)
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_34, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4e2ff290d0 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_4e2ff290d0(state, local_t2p_l760_affd952862_0, local_t2p_l761_f1fa3d661f_1, local_t2p_l762_958dc011ef_2, local_t2p_l763_8a8c0ae1d2_3, local_t2p_l764_cc48d4c60a_4, local_t2p_l765_375e29e749_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_4e2ff290d0"
    if not _by_value:
        local_t2p_l760_affd952862_0 = local_t2p_l760_affd952862_0._value if not local_t2p_l760_affd952862_0._state else local_t2p_l760_affd952862_0.get()
        local_t2p_l761_f1fa3d661f_1 = local_t2p_l761_f1fa3d661f_1._value if not local_t2p_l761_f1fa3d661f_1._state else local_t2p_l761_f1fa3d661f_1.get()
        local_t2p_l762_958dc011ef_2 = local_t2p_l762_958dc011ef_2._value if not local_t2p_l762_958dc011ef_2._state else local_t2p_l762_958dc011ef_2.get()
        local_t2p_l763_8a8c0ae1d2_3 = local_t2p_l763_8a8c0ae1d2_3._value if not local_t2p_l763_8a8c0ae1d2_3._state else local_t2p_l763_8a8c0ae1d2_3.get()
        local_t2p_l764_cc48d4c60a_4 = local_t2p_l764_cc48d4c60a_4._value if not local_t2p_l764_cc48d4c60a_4._state else local_t2p_l764_cc48d4c60a_4.get()
        local_t2p_l765_375e29e749_5 = local_t2p_l765_375e29e749_5._value if not local_t2p_l765_375e29e749_5._state else local_t2p_l765_375e29e749_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4e2ff290d0, unit_a28d0c353178, unit_f30d94d6f390
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4e2ff290d0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_5 as unit_f30d94d6f390
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_4e2ff290d0 = True
    try:
        value_7 = local_t2p_l765_375e29e749_5
        value_8 = local_t2p_l765_375e29e749_5
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, "resolve_9476", True)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_9, True)
        value_11 = local_t2p_l765_375e29e749_5
        value_12 = local_t2p_l760_affd952862_0
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l761_f1fa3d661f_1
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l762_958dc011ef_2
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l763_8a8c0ae1d2_3
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l764_cc48d4c60a_4
        value_21 = _Cell(value_20)
        def value_22(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_bd2eebb63c(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_23 = capture0._value if not capture0._state else capture0.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                value_26 = capture1._value if not capture1._state else capture1.get()
                value_27 = _Cell(value_26)
                value_28 = capture2._value if not capture2._state else capture2.get()
                value_29 = _Cell(value_28)
                value_30 = capture3._value if not capture3._state else capture3.get()
                value_31 = _Cell(value_30)
                value_32 = capture4._value if not capture4._state else capture4.get()
                value_33 = _Cell(value_32)
                return value_22(value_25, value_27, value_29, value_31, value_33)
            return _Function(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_bd2eebb63c, invoke, clone, state._function_code(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_bd2eebb63c), (state, capture0, capture1, capture2, capture3, capture4,))
        value_34 = value_22(value_13, value_15, value_17, value_19, value_21)
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_34, True)
        return None
    except _Return as returned:
        return returned.value
