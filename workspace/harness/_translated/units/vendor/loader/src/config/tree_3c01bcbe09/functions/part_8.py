# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b14a05d68c = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_b14a05d68c(state, local_t2p_l189_8a5c294126_0, local_t2p_l190_f685e4f0ec_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_b14a05d68c"
    if not _by_value:
        local_t2p_l189_8a5c294126_0 = local_t2p_l189_8a5c294126_0._value if not local_t2p_l189_8a5c294126_0._state else local_t2p_l189_8a5c294126_0.get()
        local_t2p_l190_f685e4f0ec_1 = local_t2p_l190_f685e4f0ec_1._value if not local_t2p_l190_f685e4f0ec_1._state else local_t2p_l190_f685e4f0ec_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b14a05d68c, unit_4389df72674e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b14a05d68c:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_c as unit_4389df72674e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b14a05d68c = True
    try:
        value_3 = local_t2p_l190_f685e4f0ec_1
        value_4 = local_t2p_l190_f685e4f0ec_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "tasks_4054", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "length", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        value_8 = not (value_7)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_10, True)
        value_12 = local_t2p_l190_f685e4f0ec_1
        value_13 = local_t2p_l189_8a5c294126_0
        value_14 = _Cell(value_13)
        def value_15(capture0):
            def invoke(argument1):
                return unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_ead54d8fc8(state, capture0, _Cell(argument1))
            def clone():
                value_16 = capture0._value if not capture0._state else capture0.get()
                value_17 = _Cell(value_16)
                return value_15(value_17)
            return _Function(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_ead54d8fc8, invoke, clone, state._function_code(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_ead54d8fc8), (state, capture0,))
        value_18 = value_15(value_14)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0e1d0a14e9 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_0e1d0a14e9(state, local_t2p_l336_38fbb941ca_0, local_t2p_l337_e2a8cb9c5b_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_0e1d0a14e9"
    if not _by_value:
        local_t2p_l336_38fbb941ca_0 = local_t2p_l336_38fbb941ca_0._value if not local_t2p_l336_38fbb941ca_0._state else local_t2p_l336_38fbb941ca_0.get()
        local_t2p_l337_e2a8cb9c5b_1 = local_t2p_l337_e2a8cb9c5b_1._value if not local_t2p_l337_e2a8cb9c5b_1._state else local_t2p_l337_e2a8cb9c5b_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0e1d0a14e9, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f30d94d6f390
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0e1d0a14e9:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_5 as unit_f30d94d6f390
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_0e1d0a14e9 = True
    try:
        value_3 = local_t2p_l337_e2a8cb9c5b_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_4, True)
        value_6 = local_t2p_l337_e2a8cb9c5b_1
        value_7 = local_t2p_l336_38fbb941ca_0
        value_8 = _Cell(value_7)
        def value_9(capture0):
            def invoke(argument1):
                return unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_7f14f2894d(state, capture0, _Cell(argument1))
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _Cell(value_10)
                return value_9(value_11)
            return _Function(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_7f14f2894d, invoke, clone, state._function_code(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_7f14f2894d), (state, capture0,))
        value_12 = value_9(value_8)
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c9bc22cce1 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_c9bc22cce1(state, local_t2p_l338_73e917c1d2_0, local_t2p_l339_697156627f_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_c9bc22cce1"
    if not _by_value:
        local_t2p_l338_73e917c1d2_0 = local_t2p_l338_73e917c1d2_0._value if not local_t2p_l338_73e917c1d2_0._state else local_t2p_l338_73e917c1d2_0.get()
        local_t2p_l339_697156627f_1 = local_t2p_l339_697156627f_1._value if not local_t2p_l339_697156627f_1._state else local_t2p_l339_697156627f_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c9bc22cce1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f30d94d6f390
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c9bc22cce1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_5 as unit_f30d94d6f390
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_c9bc22cce1 = True
    try:
        value_3 = local_t2p_l339_697156627f_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_6 = _storage._equal_e18b50ad06c684(value_4, value_5)
        if value_6:
            value_7 = local_t2p_l339_697156627f_1
            value_8 = local_t2p_l338_73e917c1d2_0
            value_9 = _Cell(value_8)
            def value_10(capture0):
                def invoke(argument1):
                    return fn_vendor_loader_src_config_tree_ts_t2p_asy_0e1d0a14e9(state, capture0, _Cell(argument1))
                def clone():
                    value_11 = capture0._value if not capture0._state else capture0.get()
                    value_12 = _Cell(value_11)
                    return value_10(value_12)
                return _Function(fn_vendor_loader_src_config_tree_ts_t2p_asy_0e1d0a14e9, invoke, clone, state._function_code(fn_vendor_loader_src_config_tree_ts_t2p_asy_0e1d0a14e9), (state, capture0,))
            value_13 = value_10(value_9)
            value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        else:
            value_15 = local_t2p_l339_697156627f_1
            value_16 = local_t2p_l338_73e917c1d2_0
            value_17 = _Cell(value_16)
            def value_18(capture0):
                def invoke(argument1):
                    return unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_7f14f2894d(state, capture0, _Cell(argument1))
                def clone():
                    value_19 = capture0._value if not capture0._state else capture0.get()
                    value_20 = _Cell(value_19)
                    return value_18(value_20)
                return _Function(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_7f14f2894d, invoke, clone, state._function_code(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_7f14f2894d), (state, capture0,))
            value_21 = value_18(value_17)
            value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_21, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_33f097d57c = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_33f097d57c(state, local_t2p_l414_2e85eb511f_0, local_t2p_l415_301f0c8f2d_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_33f097d57c"
    if not _by_value:
        local_t2p_l414_2e85eb511f_0 = local_t2p_l414_2e85eb511f_0._value if not local_t2p_l414_2e85eb511f_0._state else local_t2p_l414_2e85eb511f_0.get()
        local_t2p_l415_301f0c8f2d_1 = local_t2p_l415_301f0c8f2d_1._value if not local_t2p_l415_301f0c8f2d_1._state else local_t2p_l415_301f0c8f2d_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_33f097d57c, unit_0562ff66fac8, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_33f097d57c:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_7 as unit_0562ff66fac8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_33f097d57c = True
    try:
        value_3 = local_t2p_l415_301f0c8f2d_1
        value_4 = local_t2p_l415_301f0c8f2d_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "entry_6397", True)
        local_t2p_l416_80449e707c_5 = value_5
        value_7 = local_t2p_l416_80449e707c_5
        value_8 = "update"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l417_d86c330bbb_10 = value_10
        value_12 = local_t2p_l416_80449e707c_5
        value_13 = local_t2p_l417_d86c330bbb_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l418_86f5d81ddc_14 = value_14
        value_16 = local_t2p_l418_86f5d81ddc_14
        value_17 = local_t2p_l416_80449e707c_5
        value_18 = local_t2p_l417_d86c330bbb_10
        value_19 = local_t2p_l415_301f0c8f2d_1
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_19, "options_6298", True)
        value_21 = _Cell(value_20)
        value_22 = False
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = _Cell(value_23)
        value_25 = True
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_21, value_24, value_27], 3)
        local_t2p_l419_2e543eb58d_28 = _Cell(value_28)
        value_30 = local_t2p_l419_2e543eb58d_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_31, True)
        value_33 = value_32
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_33, True)
        value_35 = local_t2p_l415_301f0c8f2d_1
        value_36 = local_t2p_l414_2e85eb511f_0
        value_37 = _Cell(value_36)
        def value_38(capture0):
            def invoke(argument1):
                return unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_a377653d9e(state, capture0, _Cell(argument1))
            def clone():
                value_39 = capture0._value if not capture0._state else capture0.get()
                value_40 = _Cell(value_39)
                return value_38(value_40)
            return _Function(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_a377653d9e, invoke, clone, state._function_code(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_a377653d9e), (state, capture0,))
        value_41 = value_38(value_37)
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_35, value_41, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d1f11e6e80 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_d1f11e6e80(state, local_t2p_l447_55e12650b7_0, local_t2p_l448_5962b1b3fa_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_d1f11e6e80"
    if not _by_value:
        local_t2p_l447_55e12650b7_0 = local_t2p_l447_55e12650b7_0._value if not local_t2p_l447_55e12650b7_0._state else local_t2p_l447_55e12650b7_0.get()
        local_t2p_l448_5962b1b3fa_1 = local_t2p_l448_5962b1b3fa_1._value if not local_t2p_l448_5962b1b3fa_1._state else local_t2p_l448_5962b1b3fa_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d1f11e6e80, unit_11f35dc89608, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d1f11e6e80:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_d1f11e6e80 = True
    try:
        value_3 = local_t2p_l448_5962b1b3fa_1
        value_4 = local_t2p_l448_5962b1b3fa_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "moved_6740", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l448_5962b1b3fa_1
        value_8 = local_t2p_l447_55e12650b7_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_14a970241f(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_14a970241f, invoke, clone, state._function_code(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_14a970241f), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_9d9c0d10bc = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_9d9c0d10bc(state, local_t2p_l483_22f2ebc3d5_0, local_t2p_l484_6f79ce13b2_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_9d9c0d10bc"
    if not _by_value:
        local_t2p_l483_22f2ebc3d5_0 = local_t2p_l483_22f2ebc3d5_0._value if not local_t2p_l483_22f2ebc3d5_0._state else local_t2p_l483_22f2ebc3d5_0.get()
        local_t2p_l484_6f79ce13b2_1 = local_t2p_l484_6f79ce13b2_1._value if not local_t2p_l484_6f79ce13b2_1._state else local_t2p_l484_6f79ce13b2_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_9d9c0d10bc, unit_4389df72674e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_9d9c0d10bc:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_c as unit_4389df72674e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_9d9c0d10bc = True
    try:
        value_3 = local_t2p_l484_6f79ce13b2_1
        value_4 = "id"
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_4,))
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l484_6f79ce13b2_1
        value_8 = local_t2p_l483_22f2ebc3d5_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_5b1aa9a8ba(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_5b1aa9a8ba, invoke, clone, state._function_code(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_5b1aa9a8ba), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_10318f1906 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_10318f1906(state, local_t2p_l499_e1383f4d52_0, local_t2p_l500_93817ce5d7_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_10318f1906"
    if not _by_value:
        local_t2p_l499_e1383f4d52_0 = local_t2p_l499_e1383f4d52_0._value if not local_t2p_l499_e1383f4d52_0._state else local_t2p_l499_e1383f4d52_0.get()
        local_t2p_l500_93817ce5d7_1 = local_t2p_l500_93817ce5d7_1._value if not local_t2p_l500_93817ce5d7_1._state else local_t2p_l500_93817ce5d7_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_10318f1906, unit_015e0cf98f5c, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_10318f1906:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_a as unit_015e0cf98f5c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_10318f1906 = True
    try:
        value_3 = local_t2p_l500_93817ce5d7_1
        value_4 = local_t2p_l500_93817ce5d7_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "moved_6740", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l500_93817ce5d7_1
        value_8 = local_t2p_l499_e1383f4d52_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_bf35d79a46(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_bf35d79a46, invoke, clone, state._function_code(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_bf35d79a46), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bbc649de31 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_bbc649de31(state, local_t2p_l511_fda375da5f_0, local_t2p_l512_06d1e42187_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_bbc649de31"
    if not _by_value:
        local_t2p_l511_fda375da5f_0 = local_t2p_l511_fda375da5f_0._value if not local_t2p_l511_fda375da5f_0._state else local_t2p_l511_fda375da5f_0.get()
        local_t2p_l512_06d1e42187_1 = local_t2p_l512_06d1e42187_1._value if not local_t2p_l512_06d1e42187_1._state else local_t2p_l512_06d1e42187_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bbc649de31, unit_3e7029cebb62, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bbc649de31:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_0 as unit_3e7029cebb62
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bbc649de31 = True
    try:
        value_3 = local_t2p_l512_06d1e42187_1
        value_4 = local_t2p_l512_06d1e42187_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        local_t2p_l513_e75f8ec5d5_5 = value_5
        value_7 = local_t2p_l513_e75f8ec5d5_5
        value_8 = "resolveGroup"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l514_a1b60fd3d9_10 = value_10
        value_12 = local_t2p_l513_e75f8ec5d5_5
        value_13 = local_t2p_l514_a1b60fd3d9_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l515_5a7553e71f_14 = value_14
        value_16 = local_t2p_l515_5a7553e71f_14
        value_17 = local_t2p_l513_e75f8ec5d5_5
        value_18 = local_t2p_l514_a1b60fd3d9_10
        value_19 = local_t2p_l512_06d1e42187_1
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_19, "parent_6342", True)
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l516_ae30b01bc5_22 = _Cell(value_22)
        value_24 = local_t2p_l516_ae30b01bc5_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_25, True)
        value_27 = value_26
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_27, True)
        value_29 = local_t2p_l512_06d1e42187_1
        value_30 = local_t2p_l511_fda375da5f_0
        value_31 = _Cell(value_30)
        def value_32(capture0):
            def invoke(argument1):
                return unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_677118a921(state, capture0, _Cell(argument1))
            def clone():
                value_33 = capture0._value if not capture0._state else capture0.get()
                value_34 = _Cell(value_33)
                return value_32(value_34)
            return _Function(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_677118a921, invoke, clone, state._function_code(unit_3e7029cebb62.fn_vendor_loader_src_config_tree_ts_t2p_asy_677118a921), (state, capture0,))
        value_35 = value_32(value_31)
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_35, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_012c2fbaba = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_012c2fbaba(state, local_t2p_l532_691e756ac2_0, local_t2p_l533_ecda6dd5e5_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_012c2fbaba"
    if not _by_value:
        local_t2p_l532_691e756ac2_0 = local_t2p_l532_691e756ac2_0._value if not local_t2p_l532_691e756ac2_0._state else local_t2p_l532_691e756ac2_0.get()
        local_t2p_l533_ecda6dd5e5_1 = local_t2p_l533_ecda6dd5e5_1._value if not local_t2p_l533_ecda6dd5e5_1._state else local_t2p_l533_ecda6dd5e5_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_012c2fbaba, unit_3839177a7474, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_012c2fbaba:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_b as unit_3839177a7474
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_012c2fbaba = True
    try:
        value_3 = local_t2p_l533_ecda6dd5e5_1
        value_4 = local_t2p_l533_ecda6dd5e5_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "issues_6504", value_5, True)
        value_7 = local_t2p_l533_ecda6dd5e5_1
        value_8 = local_t2p_l532_691e756ac2_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_9d9045a2bf(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_9d9045a2bf, invoke, clone, state._function_code(unit_3839177a7474.fn_vendor_loader_src_config_tree_ts_t2p_asy_9d9045a2bf), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bde6b8be3e = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_bde6b8be3e(state, local_t2p_l594_2eb9e74e20_0, local_t2p_l595_702cd2a90c_1, local_t2p_l596_a29b823e1a_2, local_t2p_l597_1c17ea01e4_3, local_t2p_l598_9c43c683aa_4, local_t2p_l599_5709d435a3_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_bde6b8be3e"
    if not _by_value:
        local_t2p_l594_2eb9e74e20_0 = local_t2p_l594_2eb9e74e20_0._value if not local_t2p_l594_2eb9e74e20_0._state else local_t2p_l594_2eb9e74e20_0.get()
        local_t2p_l595_702cd2a90c_1 = local_t2p_l595_702cd2a90c_1._value if not local_t2p_l595_702cd2a90c_1._state else local_t2p_l595_702cd2a90c_1.get()
        local_t2p_l596_a29b823e1a_2 = local_t2p_l596_a29b823e1a_2._value if not local_t2p_l596_a29b823e1a_2._state else local_t2p_l596_a29b823e1a_2.get()
        local_t2p_l597_1c17ea01e4_3 = local_t2p_l597_1c17ea01e4_3._value if not local_t2p_l597_1c17ea01e4_3._state else local_t2p_l597_1c17ea01e4_3.get()
        local_t2p_l598_9c43c683aa_4 = local_t2p_l598_9c43c683aa_4._value if not local_t2p_l598_9c43c683aa_4._state else local_t2p_l598_9c43c683aa_4.get()
        local_t2p_l599_5709d435a3_5 = local_t2p_l599_5709d435a3_5._value if not local_t2p_l599_5709d435a3_5._state else local_t2p_l599_5709d435a3_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bde6b8be3e, unit_0562ff66fac8, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bde6b8be3e:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_7 as unit_0562ff66fac8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_bde6b8be3e = True
    try:
        value_7 = local_t2p_l599_5709d435a3_5
        value_8 = local_t2p_l599_5709d435a3_5
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8, True)
        value_10 = local_t2p_l594_2eb9e74e20_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l595_702cd2a90c_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l596_a29b823e1a_2
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l597_1c17ea01e4_3
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l598_9c43c683aa_4
        value_19 = _Cell(value_18)
        def value_20(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_ace51c24ea(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_21 = capture0._value if not capture0._state else capture0.get()
                value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                value_23 = _Cell(value_22)
                value_24 = capture1._value if not capture1._state else capture1.get()
                value_25 = _Cell(value_24)
                value_26 = capture2._value if not capture2._state else capture2.get()
                value_27 = _Cell(value_26)
                value_28 = capture3._value if not capture3._state else capture3.get()
                value_29 = _Cell(value_28)
                value_30 = capture4._value if not capture4._state else capture4.get()
                value_31 = _Cell(value_30)
                return value_20(value_23, value_25, value_27, value_29, value_31)
            return _Function(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_ace51c24ea, invoke, clone, state._function_code(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_ace51c24ea), (state, capture0, capture1, capture2, capture3, capture4,))
        value_32 = value_20(value_11, value_13, value_15, value_17, value_19)
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_7, value_9, value_32, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_imp_7b59f58000 = False
def fn_vendor_loader_src_config_tree_ts_t2p_imp_7b59f58000(state, local_t2p_l636_6650c94c34_0, local_t2p_l637_47b830c661_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_imp_7b59f58000"
    if not _by_value:
        local_t2p_l636_6650c94c34_0 = local_t2p_l636_6650c94c34_0._value if not local_t2p_l636_6650c94c34_0._state else local_t2p_l636_6650c94c34_0.get()
        local_t2p_l637_47b830c661_1 = local_t2p_l637_47b830c661_1._value if not local_t2p_l637_47b830c661_1._state else local_t2p_l637_47b830c661_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_imp_7b59f58000, unit_b616e768a14c
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_imp_7b59f58000:
        from pcc_node_runtime.runtime.units.runtime_source import import_node24_b858584169 as unit_b616e768a14c
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_imp_7b59f58000 = True
    try:
        value_3 = local_t2p_l636_6650c94c34_0
        value_4 = local_t2p_l637_47b830c661_1
        value_5 = unit_b616e768a14c.fn_t2p_rt_import_node24_ts_jsElectronNodeCo_8c658fe48b(state, "vendor/loader/src/config/tree.ts", value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b6fbb71b37 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_b6fbb71b37(state, local_t2p_l664_0e5f0726fa_0, local_t2p_l665_f03452befc_1, local_t2p_l666_e16dd55cc3_2, local_t2p_l667_78a377b956_3, local_t2p_l668_105b601752_4, local_t2p_l669_b5eb9cb06d_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_b6fbb71b37"
    if not _by_value:
        local_t2p_l664_0e5f0726fa_0 = local_t2p_l664_0e5f0726fa_0._value if not local_t2p_l664_0e5f0726fa_0._state else local_t2p_l664_0e5f0726fa_0.get()
        local_t2p_l665_f03452befc_1 = local_t2p_l665_f03452befc_1._value if not local_t2p_l665_f03452befc_1._state else local_t2p_l665_f03452befc_1.get()
        local_t2p_l666_e16dd55cc3_2 = local_t2p_l666_e16dd55cc3_2._value if not local_t2p_l666_e16dd55cc3_2._state else local_t2p_l666_e16dd55cc3_2.get()
        local_t2p_l667_78a377b956_3 = local_t2p_l667_78a377b956_3._value if not local_t2p_l667_78a377b956_3._state else local_t2p_l667_78a377b956_3.get()
        local_t2p_l668_105b601752_4 = local_t2p_l668_105b601752_4._value if not local_t2p_l668_105b601752_4._state else local_t2p_l668_105b601752_4.get()
        local_t2p_l669_b5eb9cb06d_5 = local_t2p_l669_b5eb9cb06d_5._value if not local_t2p_l669_b5eb9cb06d_5._state else local_t2p_l669_b5eb9cb06d_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b6fbb71b37, unit_015e0cf98f5c, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b6fbb71b37:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_a as unit_015e0cf98f5c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b6fbb71b37 = True
    try:
        value_7 = local_t2p_l669_b5eb9cb06d_5
        value_8 = local_t2p_l669_b5eb9cb06d_5
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8, True)
        value_10 = local_t2p_l664_0e5f0726fa_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l665_f03452befc_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l666_e16dd55cc3_2
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l667_78a377b956_3
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l668_105b601752_4
        value_19 = _Cell(value_18)
        def value_20(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_ab763e043c(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_21 = capture0._value if not capture0._state else capture0.get()
                value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                value_23 = _Cell(value_22)
                value_24 = capture1._value if not capture1._state else capture1.get()
                value_25 = _Cell(value_24)
                value_26 = capture2._value if not capture2._state else capture2.get()
                value_27 = _Cell(value_26)
                value_28 = capture3._value if not capture3._state else capture3.get()
                value_29 = _Cell(value_28)
                value_30 = capture4._value if not capture4._state else capture4.get()
                value_31 = _Cell(value_30)
                return value_20(value_23, value_25, value_27, value_29, value_31)
            return _Function(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_ab763e043c, invoke, clone, state._function_code(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_ab763e043c), (state, capture0, capture1, capture2, capture3, capture4,))
        value_32 = value_20(value_11, value_13, value_15, value_17, value_19)
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_7, value_9, value_32, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_601f0edd6e = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_601f0edd6e(state, local_t2p_l766_b9767ceb6a_0, local_t2p_l767_4e0b331f2b_1, local_t2p_l768_78a200b398_2, local_t2p_l769_9461ad846f_3, local_t2p_l770_844ab64cac_4, local_t2p_l771_ef86241590_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_601f0edd6e"
    if not _by_value:
        local_t2p_l766_b9767ceb6a_0 = local_t2p_l766_b9767ceb6a_0._value if not local_t2p_l766_b9767ceb6a_0._state else local_t2p_l766_b9767ceb6a_0.get()
        local_t2p_l767_4e0b331f2b_1 = local_t2p_l767_4e0b331f2b_1._value if not local_t2p_l767_4e0b331f2b_1._state else local_t2p_l767_4e0b331f2b_1.get()
        local_t2p_l768_78a200b398_2 = local_t2p_l768_78a200b398_2._value if not local_t2p_l768_78a200b398_2._state else local_t2p_l768_78a200b398_2.get()
        local_t2p_l769_9461ad846f_3 = local_t2p_l769_9461ad846f_3._value if not local_t2p_l769_9461ad846f_3._state else local_t2p_l769_9461ad846f_3.get()
        local_t2p_l770_844ab64cac_4 = local_t2p_l770_844ab64cac_4._value if not local_t2p_l770_844ab64cac_4._state else local_t2p_l770_844ab64cac_4.get()
        local_t2p_l771_ef86241590_5 = local_t2p_l771_ef86241590_5._value if not local_t2p_l771_ef86241590_5._state else local_t2p_l771_ef86241590_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_601f0edd6e, unit_3828966b44ff, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_601f0edd6e:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_9 as unit_3828966b44ff
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_601f0edd6e = True
    try:
        value_7 = local_t2p_l771_ef86241590_5
        value_8 = local_t2p_l771_ef86241590_5
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8, True)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_7, "url_9536", value_9, True)
        value_11 = local_t2p_l771_ef86241590_5
        value_12 = local_t2p_l766_b9767ceb6a_0
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l767_4e0b331f2b_1
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l768_78a200b398_2
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l769_9461ad846f_3
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l770_844ab64cac_4
        value_21 = _Cell(value_20)
        def value_22(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_asy_4e2ff290d0(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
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
            return _Function(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_asy_4e2ff290d0, invoke, clone, state._function_code(unit_3828966b44ff.fn_vendor_loader_src_config_tree_ts_t2p_asy_4e2ff290d0), (state, capture0, capture1, capture2, capture3, capture4,))
        value_34 = value_22(value_13, value_15, value_17, value_19, value_21)
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_34, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_863e03cf81 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_863e03cf81(state, local_t2p_l859_766004e18a_0, local_t2p_l860_be2c5d7a16_1, local_t2p_l861_4b34706d3a_2, local_t2p_l862_a313879781_3, local_t2p_l863_185c50f04b_4, local_t2p_l864_9b48ecaf9c_5, local_t2p_l865_9958778c42_6, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_863e03cf81"
    if not _by_value:
        local_t2p_l859_766004e18a_0 = local_t2p_l859_766004e18a_0._value if not local_t2p_l859_766004e18a_0._state else local_t2p_l859_766004e18a_0.get()
        local_t2p_l860_be2c5d7a16_1 = local_t2p_l860_be2c5d7a16_1._value if not local_t2p_l860_be2c5d7a16_1._state else local_t2p_l860_be2c5d7a16_1.get()
        local_t2p_l861_4b34706d3a_2 = local_t2p_l861_4b34706d3a_2._value if not local_t2p_l861_4b34706d3a_2._state else local_t2p_l861_4b34706d3a_2.get()
        local_t2p_l862_a313879781_3 = local_t2p_l862_a313879781_3._value if not local_t2p_l862_a313879781_3._state else local_t2p_l862_a313879781_3.get()
        local_t2p_l863_185c50f04b_4 = local_t2p_l863_185c50f04b_4._value if not local_t2p_l863_185c50f04b_4._state else local_t2p_l863_185c50f04b_4.get()
        local_t2p_l865_9958778c42_6 = local_t2p_l865_9958778c42_6._value if not local_t2p_l865_9958778c42_6._state else local_t2p_l865_9958778c42_6.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_863e03cf81, unit_4389df72674e, unit_51fda80c043a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_863e03cf81:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_c as unit_4389df72674e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_863e03cf81 = True
    try:
        value_8 = local_t2p_l859_766004e18a_0
        value_9 = local_t2p_l865_9958778c42_6
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_8, value_9, True)
        local_t2p_l866_cb98f1d38d_10 = value_10
        value_12 = None
        try:
            try:
                value_14 = local_t2p_l866_cb98f1d38d_10
                value_15 = local_t2p_l865_9958778c42_6
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_14, "@t2:async:9022:9026:parameterInput", value_16, True)
                value_18 = local_t2p_l866_cb98f1d38d_10
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_18, "info_9022", "info", True, True)
                value_20 = local_t2p_l866_cb98f1d38d_10
                value_21 = local_t2p_l859_766004e18a_0
                value_22 = _Cell(value_21)
                value_23 = local_t2p_l860_be2c5d7a16_1
                value_24 = _Cell(value_23)
                value_25 = local_t2p_l861_4b34706d3a_2
                value_26 = _Cell(value_25)
                value_27 = local_t2p_l862_a313879781_3
                value_28 = _Cell(value_27)
                value_29 = local_t2p_l863_185c50f04b_4
                value_30 = _Cell(value_29)
                def value_31(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_620ea24822(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_32 = capture0._value if not capture0._state else capture0.get()
                        value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                        value_34 = _Cell(value_33)
                        value_35 = capture1._value if not capture1._state else capture1.get()
                        value_36 = _Cell(value_35)
                        value_37 = capture2._value if not capture2._state else capture2.get()
                        value_38 = _Cell(value_37)
                        value_39 = capture3._value if not capture3._state else capture3.get()
                        value_40 = _Cell(value_39)
                        value_41 = capture4._value if not capture4._state else capture4.get()
                        value_42 = _Cell(value_41)
                        return value_31(value_34, value_36, value_38, value_40, value_42)
                    return _Function(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_620ea24822, invoke, clone, state._function_code(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_620ea24822), (state, capture0, capture1, capture2, capture3, capture4,))
                value_43 = value_31(value_22, value_24, value_26, value_28, value_30)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_20, value_43, True)
                raise _Return(value_44)
            except _Thrown as value_13:
                if value_13.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l867_d5f4830ac0_44 = _Cell(value_13.value)
                    value_46 = local_t2p_l866_cb98f1d38d_10
                    value_47 = local_t2p_l867_d5f4830ac0_44._value if not local_t2p_l867_d5f4830ac0_44._state else local_t2p_l867_d5f4830ac0_44.get()
                    value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_46, value_47, True)
                    value_49 = local_t2p_l866_cb98f1d38d_10
                    value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_49, True)
                    raise _Return(value_50)
                else:
                    raise
        except BaseException as value_13:
            value_12 = value_13
        if not isinstance(value_12, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_12):
                    pass
            except BaseException as value_13:
                value_12 = value_13
        if value_12 is not None:
            raise value_12
        return None
    except _Return as returned:
        return returned.value
