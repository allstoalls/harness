# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_5f136f4d1b = False
def fn_vendor_loader_src_config_tree_ts_t2p_mod_5f136f4d1b(state):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_mod_5f136f4d1b"
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_5f136f4d1b, unit_4851991deb95
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_5f136f4d1b:
        from harness._translated.units.vendor.loader.src.config import group_07bf516404 as unit_4851991deb95
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_mod_5f136f4d1b = True
    _leaf_result = None
    value_1 = state.global_vendor_loader_src_config_group_ts_t2p_mo_0841963b7c
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_859997efb0 = False
def fn_vendor_loader_src_config_tree_ts_t2p_gen_859997efb0(state, local_t2p_l112_d2555c70f0_0, local_t2p_l113_2af19f2002_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_gen_859997efb0"
    if not _by_value:
        local_t2p_l112_d2555c70f0_0 = local_t2p_l112_d2555c70f0_0._value if not local_t2p_l112_d2555c70f0_0._state else local_t2p_l112_d2555c70f0_0.get()
        local_t2p_l113_2af19f2002_1 = local_t2p_l113_2af19f2002_1._value if not local_t2p_l113_2af19f2002_1._state else local_t2p_l113_2af19f2002_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_859997efb0, unit_940be905919c, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_859997efb0:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_6 as unit_940be905919c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_859997efb0 = True
    try:
        value_3 = local_t2p_l113_2af19f2002_1
        value_4 = local_t2p_l113_2af19f2002_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l112_d2555c70f0_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_gen_756264575d(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_gen_756264575d, invoke, clone, state._function_code(unit_940be905919c.fn_vendor_loader_src_config_tree_ts_t2p_gen_756264575d), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPause_4614____a2da50e18f(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_f1df001023 = False
def fn_vendor_loader_src_config_tree_ts_t2p_gen_f1df001023(state, local_t2p_l126_a538c967b7_0, local_t2p_l127_ca7e0756c7_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_gen_f1df001023"
    if not _by_value:
        local_t2p_l126_a538c967b7_0 = local_t2p_l126_a538c967b7_0._value if not local_t2p_l126_a538c967b7_0._state else local_t2p_l126_a538c967b7_0.get()
        local_t2p_l127_ca7e0756c7_1 = local_t2p_l127_ca7e0756c7_1._value if not local_t2p_l127_ca7e0756c7_1._state else local_t2p_l127_ca7e0756c7_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_f1df001023, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b3bec980459e, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_f1df001023:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_1 as unit_b3bec980459e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_f1df001023 = True
    try:
        value_3 = local_t2p_l127_ca7e0756c7_1
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l128_3a025aedb1_4 = value_4
        value_6 = local_t2p_l128_3a025aedb1_4
        value_7 = "values"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l129_56603719a4_9 = value_9
        value_11 = local_t2p_l128_3a025aedb1_4
        value_12 = local_t2p_l129_56603719a4_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l130_57da4bd172_13 = value_13
        value_15 = local_t2p_l130_57da4bd172_13
        value_16 = local_t2p_l128_3a025aedb1_4
        value_17 = local_t2p_l129_56603719a4_9
        value_18 = local_t2p_l127_ca7e0756c7_1
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_18, True)
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "store", True)
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l131_8161343142_22 = _Cell(value_22)
        value_24 = local_t2p_l131_8161343142_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_25, True)
        value_27 = value_26
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_27, True)
        value_29 = local_t2p_l127_ca7e0756c7_1
        value_30 = local_t2p_l126_a538c967b7_0
        value_31 = _Cell(value_30)
        def value_32(capture0):
            def invoke(argument1):
                return unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_gen_c46c57aa8c(state, capture0, _Cell(argument1))
            def clone():
                value_33 = capture0._value if not capture0._state else capture0.get()
                value_34 = _Cell(value_33)
                return value_32(value_34)
            return _Function(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_gen_c46c57aa8c, invoke, clone, state._function_code(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_gen_c46c57aa8c), (state, capture0,))
        value_35 = value_32(value_31)
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_35, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_96d194cdc7 = False
def fn_vendor_loader_src_config_tree_ts_t2p_gen_96d194cdc7(state, local_t2p_l132_5f21fb8a24_0, local_t2p_l133_93c8fd8dd5_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_gen_96d194cdc7"
    if not _by_value:
        local_t2p_l132_5f21fb8a24_0 = local_t2p_l132_5f21fb8a24_0._value if not local_t2p_l132_5f21fb8a24_0._state else local_t2p_l132_5f21fb8a24_0.get()
        local_t2p_l133_93c8fd8dd5_1 = local_t2p_l133_93c8fd8dd5_1._value if not local_t2p_l133_93c8fd8dd5_1._state else local_t2p_l133_93c8fd8dd5_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_96d194cdc7, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_96d194cdc7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_96d194cdc7 = True
    try:
        value_3 = local_t2p_l133_93c8fd8dd5_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "entry_3582", "entry", False, True)
        value_5 = local_t2p_l133_93c8fd8dd5_1
        value_6 = local_t2p_l132_5f21fb8a24_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return fn_vendor_loader_src_config_tree_ts_t2p_gen_f1df001023(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(fn_vendor_loader_src_config_tree_ts_t2p_gen_f1df001023, invoke, clone, state._function_code(fn_vendor_loader_src_config_tree_ts_t2p_gen_f1df001023), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_7da1135312 = False
def fn_vendor_loader_src_config_tree_ts_t2p_gen_7da1135312(state, local_t2p_l136_ae846fa7aa_0, local_t2p_l137_81d478ef98_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_gen_7da1135312"
    if not _by_value:
        local_t2p_l136_ae846fa7aa_0 = local_t2p_l136_ae846fa7aa_0._value if not local_t2p_l136_ae846fa7aa_0._state else local_t2p_l136_ae846fa7aa_0.get()
        local_t2p_l137_81d478ef98_1 = local_t2p_l137_81d478ef98_1._value if not local_t2p_l137_81d478ef98_1._state else local_t2p_l137_81d478ef98_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_7da1135312, unit_015e0cf98f5c, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_7da1135312:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_a as unit_015e0cf98f5c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_7da1135312 = True
    try:
        value_3 = local_t2p_l137_81d478ef98_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = local_t2p_l136_ae846fa7aa_0
        value_6 = _Cell(value_5)
        def value_7(capture0):
            def invoke(argument1):
                return unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_gen_59eacd750b(state, capture0, _Cell(argument1))
            def clone():
                value_8 = capture0._value if not capture0._state else capture0.get()
                value_9 = _Cell(value_8)
                return value_7(value_9)
            return _Function(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_gen_59eacd750b, invoke, clone, state._function_code(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_gen_59eacd750b), (state, capture0,))
        value_10 = value_7(value_6)
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPause_4614____a2da50e18f(state, value_3, value_4, value_10, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_815fde110e = False
def fn_vendor_loader_src_config_tree_ts_t2p_cal_815fde110e(state, local_t2p_l170_ee05324780_0, local_t2p_l171_a234491217_1, local_t2p_l172_329f1406cf_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_cal_815fde110e"
    if not _by_value:
        local_t2p_l170_ee05324780_0 = local_t2p_l170_ee05324780_0._value if not local_t2p_l170_ee05324780_0._state else local_t2p_l170_ee05324780_0.get()
        local_t2p_l171_a234491217_1 = local_t2p_l171_a234491217_1._value if not local_t2p_l171_a234491217_1._state else local_t2p_l171_a234491217_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_815fde110e, unit_3e7029cebb62
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_815fde110e:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_0 as unit_3e7029cebb62
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_cal_815fde110e = True
    try:
        value_4 = local_t2p_l170_ee05324780_0
        value_5 = local_t2p_l171_a234491217_1
        value_6 = unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_met_e624c9682f(state, value_4, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_25c1b44385 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_25c1b44385(state, local_t2p_l201_6cec617665_0, local_t2p_l202_29620d5fd4_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_25c1b44385"
    if not _by_value:
        local_t2p_l201_6cec617665_0 = local_t2p_l201_6cec617665_0._value if not local_t2p_l201_6cec617665_0._state else local_t2p_l201_6cec617665_0.get()
        local_t2p_l202_29620d5fd4_1 = local_t2p_l202_29620d5fd4_1._value if not local_t2p_l202_29620d5fd4_1._state else local_t2p_l202_29620d5fd4_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_25c1b44385, unit_0562ff66fac8, unit_a28d0c353178, unit_a3f5c78ce292, unit_b3bec980459e
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_25c1b44385:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_7 as unit_0562ff66fac8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_1 as unit_b3bec980459e
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_25c1b44385 = True
    try:
        value_3 = local_t2p_l202_29620d5fd4_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l202_29620d5fd4_1
            value_7 = local_t2p_l201_6cec617665_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_84bee40ea2(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_84bee40ea2, invoke, clone, state._function_code(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_84bee40ea2), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l202_29620d5fd4_1
            value_15 = local_t2p_l201_6cec617665_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_9253ba7154(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_9253ba7154, invoke, clone, state._function_code(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_9253ba7154), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_33e633b987 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_33e633b987(state, local_t2p_l342_b343c6b969_0, local_t2p_l343_a5205c3b57_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_33e633b987"
    if not _by_value:
        local_t2p_l342_b343c6b969_0 = local_t2p_l342_b343c6b969_0._value if not local_t2p_l342_b343c6b969_0._state else local_t2p_l342_b343c6b969_0.get()
        local_t2p_l343_a5205c3b57_1 = local_t2p_l343_a5205c3b57_1._value if not local_t2p_l343_a5205c3b57_1._state else local_t2p_l343_a5205c3b57_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_33e633b987, unit_a28d0c353178, unit_f30d94d6f390
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_33e633b987:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_5 as unit_f30d94d6f390
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_33e633b987 = True
    try:
        value_3 = local_t2p_l343_a5205c3b57_1
        value_4 = local_t2p_l343_a5205c3b57_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "options_5465", value_5, True)
        value_7 = local_t2p_l343_a5205c3b57_1
        value_8 = local_t2p_l342_b343c6b969_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_26de934a46(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_26de934a46, invoke, clone, state._function_code(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_26de934a46), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_met_14ca6aa1b0 = False
def fn_vendor_loader_src_config_tree_ts_t2p_met_14ca6aa1b0(state, local_t2p_l351_b2d5fd1391_0, local_t2p_l352_a99d0414e6_1, local_t2p_l353_e7ab0aad91_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_met_14ca6aa1b0"
    if not _by_value:
        local_t2p_l352_a99d0414e6_1 = local_t2p_l352_a99d0414e6_1._value if not local_t2p_l352_a99d0414e6_1._state else local_t2p_l352_a99d0414e6_1.get()
        local_t2p_l353_e7ab0aad91_2 = local_t2p_l353_e7ab0aad91_2._value if not local_t2p_l353_e7ab0aad91_2._state else local_t2p_l353_e7ab0aad91_2.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_14ca6aa1b0, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_14ca6aa1b0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_met_14ca6aa1b0 = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "entry", False, True)
        local_t2p_l354_3cc7795cc5_4 = value_4
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "group", False, True)
        local_t2p_l355_f589554cb5_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "legacy", False, True)
        local_t2p_l356_bd67c8ae33_8 = value_8
        value_10 = local_t2p_l354_3cc7795cc5_4
        value_11 = local_t2p_l352_a99d0414e6_1
        local_t2p_l357_942e417ea2_11 = value_11
        value_13 = local_t2p_l357_942e417ea2_11
        value_14 = "resolve"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_13, value_15, True)
        local_t2p_l358_0a0b7adb78_16 = value_16
        value_18 = local_t2p_l357_942e417ea2_11
        value_19 = local_t2p_l358_0a0b7adb78_16
        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_18, value_19, True)
        local_t2p_l359_4d42653e51_20 = value_20
        value_22 = local_t2p_l359_4d42653e51_20
        value_23 = local_t2p_l357_942e417ea2_11
        value_24 = local_t2p_l358_0a0b7adb78_16
        value_25 = local_t2p_l353_e7ab0aad91_2
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_26], 1)
        local_t2p_l360_0fb3d2e78f_27 = _Cell(value_27)
        value_29 = local_t2p_l360_0fb3d2e78f_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_22, value_23, value_24, value_30, True)
        value_32 = value_31
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_32, True)
        value_34 = local_t2p_l355_f589554cb5_6
        value_35 = local_t2p_l354_3cc7795cc5_4
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35, True)
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "parent", True)
        value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_34, value_37, True)
        value_39 = local_t2p_l356_bd67c8ae33_8
        value_40 = local_t2p_l354_3cc7795cc5_4
        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40, True)
        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_41, "options", True)
        value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_39, value_42, True)
        value_44 = local_t2p_l355_f589554cb5_6
        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44, True)
        local_t2p_l361_5f6d7b4964_45 = value_45
        value_47 = local_t2p_l361_5f6d7b4964_45
        value_48 = "remove"
        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
        value_50 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_47, value_49, True)
        local_t2p_l362_879b73cb89_50 = value_50
        value_52 = local_t2p_l361_5f6d7b4964_45
        value_53 = local_t2p_l362_879b73cb89_50
        value_54 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_52, value_53, True)
        local_t2p_l363_609a962c3d_54 = value_54
        value_56 = local_t2p_l363_609a962c3d_54
        value_57 = local_t2p_l361_5f6d7b4964_45
        value_58 = local_t2p_l362_879b73cb89_50
        value_59 = local_t2p_l356_bd67c8ae33_8
        value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59, True)
        value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_60, "id", True)
        value_62 = _Cell(value_61)
        value_63 = _Vector([value_62], 1)
        local_t2p_l364_986e6144f4_63 = _Cell(value_63)
        value_65 = local_t2p_l364_986e6144f4_63
        value_66 = value_65
        value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_56, value_57, value_58, value_66, True)
        value_68 = value_67
        value_69 = local_t2p_l355_f589554cb5_6
        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69, True)
        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_70, "tree", True)
        local_t2p_l365_dc11485d25_71 = value_71
        value_73 = local_t2p_l365_dc11485d25_71
        value_74 = "commit"
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
        value_76 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_73, value_75, True)
        local_t2p_l366_a68c10f84e_76 = value_76
        value_78 = local_t2p_l365_dc11485d25_71
        value_79 = local_t2p_l366_a68c10f84e_76
        value_80 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_78, value_79, True)
        local_t2p_l367_14d9630820_80 = value_80
        value_82 = local_t2p_l367_14d9630820_80
        value_83 = local_t2p_l365_dc11485d25_71
        value_84 = local_t2p_l366_a68c10f84e_76
        value_85 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l368_362cc58a57_85 = value_85
        value_87 = local_t2p_l368_362cc58a57_85
        value_88 = local_t2p_l356_bd67c8ae33_8
        value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_88, True)
        value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_89, "id", True)
        value_91 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_87, "id", value_90, True)
        value_92 = local_t2p_l368_362cc58a57_85
        value_93 = local_t2p_l355_f589554cb5_6
        value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_93, True)
        value_95 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_92, "group", value_94, True)
        value_96 = local_t2p_l368_362cc58a57_85
        value_97 = local_t2p_l356_bd67c8ae33_8
        value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97, True)
        value_99 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_96, "legacy", value_98, True)
        value_100 = local_t2p_l368_362cc58a57_85
        value_101 = value_100
        value_102 = _Cell(value_101)
        value_103 = _Vector([value_102], 1)
        local_t2p_l369_94f30f14f9_103 = _Cell(value_103)
        value_105 = local_t2p_l369_94f30f14f9_103
        value_106 = value_105
        value_107 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_82, value_83, value_84, value_106, True)
        value_108 = value_107
        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_109
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_8e97075fdc = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_8e97075fdc(state, local_t2p_l463_04970c883d_0, local_t2p_l464_06b95a23fa_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_8e97075fdc"
    if not _by_value:
        local_t2p_l463_04970c883d_0 = local_t2p_l463_04970c883d_0._value if not local_t2p_l463_04970c883d_0._state else local_t2p_l463_04970c883d_0.get()
        local_t2p_l464_06b95a23fa_1 = local_t2p_l464_06b95a23fa_1._value if not local_t2p_l464_06b95a23fa_1._state else local_t2p_l464_06b95a23fa_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_8e97075fdc, unit_4389df72674e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_8e97075fdc:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_c as unit_4389df72674e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_8e97075fdc = True
    try:
        value_3 = local_t2p_l464_06b95a23fa_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "source_6432", True)
        local_t2p_l465_674f3ec0aa_4 = value_4
        value_6 = local_t2p_l465_674f3ec0aa_4
        value_7 = "unlink"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l466_b2a921a891_9 = value_9
        value_11 = local_t2p_l465_674f3ec0aa_4
        value_12 = local_t2p_l466_b2a921a891_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l467_77efe3b9a4_13 = value_13
        value_15 = local_t2p_l467_77efe3b9a4_13
        value_16 = local_t2p_l465_674f3ec0aa_4
        value_17 = local_t2p_l466_b2a921a891_9
        value_18 = local_t2p_l464_06b95a23fa_1
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_18, "entry_6397", True)
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "options", True)
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l468_2160f67ed6_22 = _Cell(value_22)
        value_24 = local_t2p_l468_2160f67ed6_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_25, True)
        value_27 = value_26
        value_28 = local_t2p_l464_06b95a23fa_1
        value_29 = local_t2p_l463_04970c883d_0
        value_30 = _Cell(value_29)
        def value_31(capture0):
            def invoke(argument1):
                return unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_1ea8a540d4(state, capture0, _Cell(argument1))
            def clone():
                value_32 = capture0._value if not capture0._state else capture0.get()
                value_33 = _Cell(value_32)
                return value_31(value_33)
            return _Function(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_1ea8a540d4, invoke, clone, state._function_code(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_1ea8a540d4), (state, capture0,))
        value_34 = value_31(value_30)
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_34, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_abea4ed5fc = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_abea4ed5fc(state, local_t2p_l495_67f356c5ec_0, local_t2p_l496_5b2a6fdfe1_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_abea4ed5fc"
    if not _by_value:
        local_t2p_l495_67f356c5ec_0 = local_t2p_l495_67f356c5ec_0._value if not local_t2p_l495_67f356c5ec_0._state else local_t2p_l495_67f356c5ec_0.get()
        local_t2p_l496_5b2a6fdfe1_1 = local_t2p_l496_5b2a6fdfe1_1._value if not local_t2p_l496_5b2a6fdfe1_1._state else local_t2p_l496_5b2a6fdfe1_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_abea4ed5fc, unit_4389df72674e, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_abea4ed5fc:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_c as unit_4389df72674e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_abea4ed5fc = True
    try:
        value_3 = local_t2p_l496_5b2a6fdfe1_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_3, True)
        if value_4:
            value_5 = local_t2p_l496_5b2a6fdfe1_1
            value_6 = local_t2p_l495_67f356c5ec_0
            value_7 = _Cell(value_6)
            def value_8(capture0):
                def invoke(argument1):
                    return unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_24bff86268(state, capture0, _Cell(argument1))
                def clone():
                    value_9 = capture0._value if not capture0._state else capture0.get()
                    value_10 = _Cell(value_9)
                    return value_8(value_10)
                return _Function(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_24bff86268, invoke, clone, state._function_code(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_24bff86268), (state, capture0,))
            value_11 = value_8(value_7)
            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        else:
            value_13 = local_t2p_l496_5b2a6fdfe1_1
            value_14 = local_t2p_l495_67f356c5ec_0
            value_15 = _Cell(value_14)
            def value_16(capture0):
                def invoke(argument1):
                    return fn_vendor_loader_src_config_tree_ts_t2p_asy_8e97075fdc(state, capture0, _Cell(argument1))
                def clone():
                    value_17 = capture0._value if not capture0._state else capture0.get()
                    value_18 = _Cell(value_17)
                    return value_16(value_18)
                return _Function(fn_vendor_loader_src_config_tree_ts_t2p_asy_8e97075fdc, invoke, clone, state._function_code(fn_vendor_loader_src_config_tree_ts_t2p_asy_8e97075fdc), (state, capture0,))
            value_19 = value_16(value_15)
            value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_19, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c0a5fce888 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_c0a5fce888(state, local_t2p_l505_c54c4e8bce_0, local_t2p_l506_edb8dfdf9f_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_c0a5fce888"
    if not _by_value:
        local_t2p_l505_c54c4e8bce_0 = local_t2p_l505_c54c4e8bce_0._value if not local_t2p_l505_c54c4e8bce_0._state else local_t2p_l505_c54c4e8bce_0.get()
        local_t2p_l506_edb8dfdf9f_1 = local_t2p_l506_edb8dfdf9f_1._value if not local_t2p_l506_edb8dfdf9f_1._state else local_t2p_l506_edb8dfdf9f_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c0a5fce888, unit_4389df72674e, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_b3bec980459e, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c0a5fce888:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_c as unit_4389df72674e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_1 as unit_b3bec980459e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c0a5fce888 = True
    try:
        value_3 = local_t2p_l506_edb8dfdf9f_1
        value_4 = local_t2p_l506_edb8dfdf9f_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "target_6693", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "tree", True)
        value_7 = local_t2p_l506_edb8dfdf9f_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, "source_6432", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "tree", True)
        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_6, value_9, True)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
        if value_13:
            value_15 = _Vector([], 0)
            local_t2p_l507_974132fc1e_15 = _Cell(value_15)
            value_17 = local_t2p_l507_974132fc1e_15
            value_18 = value_17
            value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_18, True)
            value_14 = value_19
        else:
            def value_20():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_cal_bfb1c16659(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_20()
                return _Function(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_cal_bfb1c16659, invoke, clone, state._function_code(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_cal_bfb1c16659), (state, ))
            value_21 = value_20()
            value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_loader_src_config_tree_ts:2595", "members", 1.0, "", True, True, value_21, True)
            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_24 = local_t2p_l506_edb8dfdf9f_1
            value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_24, "entry_6397", True)
            value_26 = _Cell(value_25)
            value_27 = _Vector([value_26], 1)
            local_t2p_l508_c00033ee7a_27 = _Cell(value_27)
            value_29 = local_t2p_l508_c00033ee7a_27
            value_30 = value_29
            value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_22, value_23, value_30, "members", True, True)
            value_14 = value_31
        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_14, True)
        value_33 = local_t2p_l506_edb8dfdf9f_1
        value_34 = local_t2p_l505_c54c4e8bce_0
        value_35 = _Cell(value_34)
        def value_36(capture0):
            def invoke(argument1):
                return unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_b9963d0a96(state, capture0, _Cell(argument1))
            def clone():
                value_37 = capture0._value if not capture0._state else capture0.get()
                value_38 = _Cell(value_37)
                return value_36(value_38)
            return _Function(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_b9963d0a96, invoke, clone, state._function_code(unit_b3bec980459e.fn_vendor_loader_src_config_tree_ts_t2p_asy_b9963d0a96), (state, capture0,))
        value_39 = value_36(value_35)
        value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_33, value_39, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d04e2b103b = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_d04e2b103b(state, local_t2p_l528_c499f3437c_0, local_t2p_l529_e1ecbfe862_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_d04e2b103b"
    if not _by_value:
        local_t2p_l528_c499f3437c_0 = local_t2p_l528_c499f3437c_0._value if not local_t2p_l528_c499f3437c_0._state else local_t2p_l528_c499f3437c_0.get()
        local_t2p_l529_e1ecbfe862_1 = local_t2p_l529_e1ecbfe862_1._value if not local_t2p_l529_e1ecbfe862_1._state else local_t2p_l529_e1ecbfe862_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d04e2b103b, unit_4389df72674e, unit_4ff413ae5149, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d04e2b103b:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_c as unit_4389df72674e
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_d as unit_4ff413ae5149
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d04e2b103b = True
    try:
        value_3 = local_t2p_l529_e1ecbfe862_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l529_e1ecbfe862_1
            value_7 = local_t2p_l528_c499f3437c_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_fff3f556eb(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_fff3f556eb, invoke, clone, state._function_code(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_fff3f556eb), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l529_e1ecbfe862_1
            value_15 = local_t2p_l528_c499f3437c_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_b0f0d1891e(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_b0f0d1891e, invoke, clone, state._function_code(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_asy_b0f0d1891e), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_imp_b0942914b9 = False
def fn_vendor_loader_src_config_tree_ts_t2p_imp_b0942914b9(state, local_t2p_l670_82db0306ec_0, local_t2p_l671_de96e09137_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_imp_b0942914b9"
    if not _by_value:
        local_t2p_l670_82db0306ec_0 = local_t2p_l670_82db0306ec_0._value if not local_t2p_l670_82db0306ec_0._state else local_t2p_l670_82db0306ec_0.get()
        local_t2p_l671_de96e09137_1 = local_t2p_l671_de96e09137_1._value if not local_t2p_l671_de96e09137_1._state else local_t2p_l671_de96e09137_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_imp_b0942914b9, unit_b616e768a14c
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_imp_b0942914b9:
        from pcc_node_runtime.runtime.units.runtime_source import import_node24_b858584169 as unit_b616e768a14c
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_imp_b0942914b9 = True
    try:
        value_3 = local_t2p_l670_82db0306ec_0
        value_4 = local_t2p_l671_de96e09137_1
        value_5 = unit_b616e768a14c.fn_t2p_rt_import_node24_ts_jsElectronNodeCo_8c658fe48b(state, "vendor/loader/src/config/tree.ts", value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f9f3f33e71 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_f9f3f33e71(state, local_t2p_l703_80f3c30de0_0, local_t2p_l704_98633b8250_1, local_t2p_l705_e7f5534963_2, local_t2p_l706_09657225a7_3, local_t2p_l707_808941561b_4, local_t2p_l708_5e30f2c0b4_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_f9f3f33e71"
    if not _by_value:
        local_t2p_l703_80f3c30de0_0 = local_t2p_l703_80f3c30de0_0._value if not local_t2p_l703_80f3c30de0_0._state else local_t2p_l703_80f3c30de0_0.get()
        local_t2p_l704_98633b8250_1 = local_t2p_l704_98633b8250_1._value if not local_t2p_l704_98633b8250_1._state else local_t2p_l704_98633b8250_1.get()
        local_t2p_l705_e7f5534963_2 = local_t2p_l705_e7f5534963_2._value if not local_t2p_l705_e7f5534963_2._state else local_t2p_l705_e7f5534963_2.get()
        local_t2p_l706_09657225a7_3 = local_t2p_l706_09657225a7_3._value if not local_t2p_l706_09657225a7_3._state else local_t2p_l706_09657225a7_3.get()
        local_t2p_l707_808941561b_4 = local_t2p_l707_808941561b_4._value if not local_t2p_l707_808941561b_4._state else local_t2p_l707_808941561b_4.get()
        local_t2p_l708_5e30f2c0b4_5 = local_t2p_l708_5e30f2c0b4_5._value if not local_t2p_l708_5e30f2c0b4_5._state else local_t2p_l708_5e30f2c0b4_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f9f3f33e71, unit_3828966b44ff, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f9f3f33e71:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_9 as unit_3828966b44ff
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_f9f3f33e71 = True
    try:
        value_7 = local_t2p_l708_5e30f2c0b4_5
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, "error_9637", True)
        local_t2p_l709_b1faa52625_8 = value_8
        value_10 = local_t2p_l706_09657225a7_3
        value_11 = local_t2p_l709_b1faa52625_8
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_10, value_11, True)
        value_13 = local_t2p_l709_b1faa52625_8
        value_14 = value_13
        value_15 = value_14
        value_16 = local_t2p_l708_5e30f2c0b4_5
        value_17 = local_t2p_l703_80f3c30de0_0
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l704_98633b8250_1
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l705_e7f5534963_2
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l706_09657225a7_3
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l707_808941561b_4
        value_26 = _Cell(value_25)
        def value_27(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_asy_7eef5a08f8(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_28 = capture0._value if not capture0._state else capture0.get()
                value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                value_30 = _Cell(value_29)
                value_31 = capture1._value if not capture1._state else capture1.get()
                value_32 = _Cell(value_31)
                value_33 = capture2._value if not capture2._state else capture2.get()
                value_34 = _Cell(value_33)
                value_35 = capture3._value if not capture3._state else capture3.get()
                value_36 = _Cell(value_35)
                value_37 = capture4._value if not capture4._state else capture4.get()
                value_38 = _Cell(value_37)
                return value_27(value_30, value_32, value_34, value_36, value_38)
            return _Function(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_asy_7eef5a08f8, invoke, clone, state._function_code(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_asy_7eef5a08f8), (state, capture0, capture1, capture2, capture3, capture4,))
        value_39 = value_27(value_18, value_20, value_22, value_24, value_26)
        value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_39, True)
        return None
    except _Return as returned:
        return returned.value
