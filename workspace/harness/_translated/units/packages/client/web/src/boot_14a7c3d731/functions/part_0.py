# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_ts_t2p_modu_ff795af272 = False
def fn_packages_client_web_src_boot_ts_t2p_modu_ff795af272(state):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_modu_ff795af272"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_modu_ff795af272, unit_9c5df2260528
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_modu_ff795af272:
        from harness._translated.units.packages.client.web.src import mount_5baeb50588 as unit_9c5df2260528
        _linked_fn_packages_client_web_src_boot_ts_t2p_modu_ff795af272 = True
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_mount_ts_t2p_mod_f5d82ddd96
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_a94aedc261 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_a94aedc261(state, local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_a94aedc261"
    if not _by_value:
        local_t2p_l101_11840e347f_0 = local_t2p_l101_11840e347f_0._value if not local_t2p_l101_11840e347f_0._state else local_t2p_l101_11840e347f_0.get()
        local_t2p_l102_cfdbf1cea5_1 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_a94aedc261, unit_4d89f1d7a209, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_ff604e797b52
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_a94aedc261:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_7 as unit_ff604e797b52
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_a94aedc261 = True
    try:
        value_3 = local_t2p_l102_cfdbf1cea5_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        local_t2p_l103_c6600a5705_4 = value_4
        value_6 = "manifest"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        local_t2p_l104_7e36effbcb_7 = value_7
        value_9 = local_t2p_l102_cfdbf1cea5_1
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_9, "modules_3508", True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "manifest", True)
        local_t2p_l105_94afa48e74_11 = value_11
        value_13 = local_t2p_l103_c6600a5705_4
        value_14 = local_t2p_l104_7e36effbcb_7
        value_15 = local_t2p_l105_94afa48e74_11
        value_16 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_13, value_14, value_15, True, True)
        value_17 = local_t2p_l105_94afa48e74_11
        value_18 = value_17
        value_19 = value_18
        value_20 = local_t2p_l102_cfdbf1cea5_1
        value_21 = local_t2p_l101_11840e347f_0
        value_22 = _Cell(value_21)
        def value_23(capture0):
            def invoke(argument1):
                return unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_asyn_f329de291d(state, capture0, _Cell(argument1))
            def clone():
                value_24 = capture0._value if not capture0._state else capture0.get()
                value_25 = _Cell(value_24)
                return value_23(value_25)
            return _Function(unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_asyn_f329de291d, invoke, clone, state._function_code(unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_asyn_f329de291d), (state, capture0,))
        value_26 = value_23(value_22)
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_26, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_9dc60204a1 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_9dc60204a1(state, local_t2p_l163_2b47db7f96_0, local_t2p_l164_eedf7b2887_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_9dc60204a1"
    if not _by_value:
        local_t2p_l163_2b47db7f96_0 = local_t2p_l163_2b47db7f96_0._value if not local_t2p_l163_2b47db7f96_0._state else local_t2p_l163_2b47db7f96_0.get()
        local_t2p_l164_eedf7b2887_1 = local_t2p_l164_eedf7b2887_1._value if not local_t2p_l164_eedf7b2887_1._state else local_t2p_l164_eedf7b2887_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_9dc60204a1, unit_a28d0c353178, unit_b90ca878708d
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_9dc60204a1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_f as unit_b90ca878708d
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_9dc60204a1 = True
    try:
        value_3 = local_t2p_l164_eedf7b2887_1
        value_4 = local_t2p_l164_eedf7b2887_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "@t2:async:2099:2136:parameterInput", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l164_eedf7b2887_1
        value_8 = local_t2p_l163_2b47db7f96_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_a6841a470a(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_a6841a470a, invoke, clone, state._function_code(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_a6841a470a), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_b92694bc75 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_b92694bc75(state, local_t2p_l180_1b5db7117d_0, local_t2p_l181_d33c509333_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_b92694bc75"
    if not _by_value:
        local_t2p_l180_1b5db7117d_0 = local_t2p_l180_1b5db7117d_0._value if not local_t2p_l180_1b5db7117d_0._state else local_t2p_l180_1b5db7117d_0.get()
        local_t2p_l181_d33c509333_1 = local_t2p_l181_d33c509333_1._value if not local_t2p_l181_d33c509333_1._state else local_t2p_l181_d33c509333_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_b92694bc75, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f1f35b87b8a3
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_b92694bc75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_b as unit_f1f35b87b8a3
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_b92694bc75 = True
    try:
        value_3 = local_t2p_l181_d33c509333_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "page", True)
        local_t2p_l182_cadb927072_5 = value_5
        value_7 = local_t2p_l182_cadb927072_5
        value_8 = "dispose"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l183_c8ce4b4dfb_10 = value_10
        value_12 = local_t2p_l182_cadb927072_5
        value_13 = local_t2p_l183_c8ce4b4dfb_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l184_b59a86a168_14 = value_14
        value_16 = local_t2p_l184_b59a86a168_14
        value_17 = local_t2p_l182_cadb927072_5
        value_18 = local_t2p_l183_c8ce4b4dfb_10
        value_19 = _Vector([], 0)
        local_t2p_l185_cf50a3ed13_19 = _Cell(value_19)
        value_21 = local_t2p_l185_cf50a3ed13_19
        value_22 = value_21
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_22, True)
        value_24 = value_23
        value_25 = local_t2p_l181_d33c509333_1
        value_26 = local_t2p_l180_1b5db7117d_0
        value_27 = _Cell(value_26)
        def value_28(capture0):
            def invoke(argument1):
                return unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_e06b5065eb(state, capture0, _Cell(argument1))
            def clone():
                value_29 = capture0._value if not capture0._state else capture0.get()
                value_30 = _Cell(value_29)
                return value_28(value_30)
            return _Function(unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_e06b5065eb, invoke, clone, state._function_code(unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_e06b5065eb), (state, capture0,))
        value_31 = value_28(value_27)
        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_31, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_78ee7a4afa = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_78ee7a4afa(state, local_t2p_l228_6a7fb1bc94_0, local_t2p_l229_5aaa784563_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_78ee7a4afa"
    if not _by_value:
        local_t2p_l228_6a7fb1bc94_0 = local_t2p_l228_6a7fb1bc94_0._value if not local_t2p_l228_6a7fb1bc94_0._state else local_t2p_l228_6a7fb1bc94_0.get()
        local_t2p_l229_5aaa784563_1 = local_t2p_l229_5aaa784563_1._value if not local_t2p_l229_5aaa784563_1._state else local_t2p_l229_5aaa784563_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_78ee7a4afa, unit_4d89f1d7a209, unit_86eb62d5ffa7, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_78ee7a4afa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_8 as unit_86eb62d5ffa7
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_78ee7a4afa = True
    try:
        value_3 = local_t2p_l229_5aaa784563_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        local_t2p_l230_8e22a7c75d_4 = value_4
        value_6 = "stopDragRecall"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        local_t2p_l231_a364d5672e_7 = value_7
        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        local_t2p_l232_30d45adcf1_9 = value_9
        value_11 = local_t2p_l230_8e22a7c75d_4
        value_12 = local_t2p_l231_a364d5672e_7
        value_13 = local_t2p_l232_30d45adcf1_9
        value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_11, value_12, value_13, True, True)
        value_15 = local_t2p_l232_30d45adcf1_9
        value_16 = value_15
        value_17 = value_16
        value_18 = local_t2p_l229_5aaa784563_1
        value_19 = local_t2p_l228_6a7fb1bc94_0
        value_20 = _Cell(value_19)
        def value_21(capture0):
            def invoke(argument1):
                return unit_86eb62d5ffa7.fn_packages_client_web_src_boot_ts_t2p_asyn_6c6eb08d07(state, capture0, _Cell(argument1))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                return value_21(value_23)
            return _Function(unit_86eb62d5ffa7.fn_packages_client_web_src_boot_ts_t2p_asyn_6c6eb08d07, invoke, clone, state._function_code(unit_86eb62d5ffa7.fn_packages_client_web_src_boot_ts_t2p_asyn_6c6eb08d07), (state, capture0,))
        value_24 = value_21(value_20)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_24, True)
        return None
    except _Return as returned:
        return returned.value
