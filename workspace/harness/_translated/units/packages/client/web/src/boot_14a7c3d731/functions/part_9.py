# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_ts_t2p_modu_cfff88e07a = False
def fn_packages_client_web_src_boot_ts_t2p_modu_cfff88e07a(state):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_modu_cfff88e07a"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_modu_cfff88e07a, unit_8708833b1cd3
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_modu_cfff88e07a:
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        _linked_fn_packages_client_web_src_boot_ts_t2p_modu_cfff88e07a = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_packages_client_web_src_boot_ts_t2p_modu_6d9692109c = False
def fn_packages_client_web_src_boot_ts_t2p_modu_6d9692109c(state):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_modu_6d9692109c"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_modu_6d9692109c, unit_7f5e3bef4316
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_modu_6d9692109c:
        from harness._translated.units.packages.client.web.src import seed_0bc9dab680 as unit_7f5e3bef4316
        _linked_fn_packages_client_web_src_boot_ts_t2p_modu_6d9692109c = True
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_seed_ts_t2p_modu_cfb692a36b
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_9f780a306a = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_9f780a306a(state, local_t2p_l15_c11a0aeb31_0, local_t2p_l16_0ee134e0ea_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_9f780a306a"
    if not _by_value:
        local_t2p_l15_c11a0aeb31_0 = local_t2p_l15_c11a0aeb31_0._value if not local_t2p_l15_c11a0aeb31_0._state else local_t2p_l15_c11a0aeb31_0.get()
        local_t2p_l16_0ee134e0ea_1 = local_t2p_l16_0ee134e0ea_1._value if not local_t2p_l16_0ee134e0ea_1._state else local_t2p_l16_0ee134e0ea_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_9f780a306a, unit_51fda80c043a, unit_7b3fe7ddb961, unit_86eb62d5ffa7, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_9f780a306a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_8 as unit_86eb62d5ffa7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_9f780a306a = True
    try:
        value_3 = local_t2p_l16_0ee134e0ea_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "page", True)
        local_t2p_l17_abcbcd630c_5 = value_5
        value_7 = local_t2p_l17_abcbcd630c_5
        value_8 = "fail"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l18_8601e4b9fd_10 = value_10
        value_12 = local_t2p_l17_abcbcd630c_5
        value_13 = local_t2p_l18_8601e4b9fd_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l19_4c1a73dcb3_14 = value_14
        value_16 = local_t2p_l19_4c1a73dcb3_14
        value_17 = local_t2p_l17_abcbcd630c_5
        value_18 = local_t2p_l18_8601e4b9fd_10
        value_19 = local_t2p_l16_0ee134e0ea_1
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_19, "reason_4884", True)
        value_21 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsInstanceOf_100757____430576beaf(state, value_20, value_21, True)
        value_23 = value_22
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_24, True)
        if value_25:
            value_27 = local_t2p_l16_0ee134e0ea_1
            value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_27, "reason_4884", True)
            value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "message", True)
            value_26 = value_29
        else:
            value_30 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "String", True, True)
            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_32 = local_t2p_l16_0ee134e0ea_1
            value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_32, "reason_4884", True)
            value_34 = _Cell(value_33)
            value_35 = _Vector([value_34], 1)
            local_t2p_l20_414de710bd_35 = _Cell(value_35)
            value_37 = local_t2p_l20_414de710bd_35
            value_38 = value_37
            value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_30, value_31, value_38, "String", True, True)
            value_26 = value_39
        value_40 = _Cell(value_26)
        value_41 = _Vector([value_40], 1)
        local_t2p_l21_5df930dc86_41 = _Cell(value_41)
        value_43 = local_t2p_l21_5df930dc86_41
        value_44 = value_43
        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_44, True)
        value_46 = value_45
        value_47 = local_t2p_l16_0ee134e0ea_1
        value_48 = local_t2p_l15_c11a0aeb31_0
        value_49 = _Cell(value_48)
        def value_50(capture0):
            def invoke(argument1):
                return unit_86eb62d5ffa7.fn_packages_client_web_src_boot_ts_t2p_asyn_7faa351037(state, capture0, _Cell(argument1))
            def clone():
                value_51 = capture0._value if not capture0._state else capture0.get()
                value_52 = _Cell(value_51)
                return value_50(value_52)
            return _Function(unit_86eb62d5ffa7.fn_packages_client_web_src_boot_ts_t2p_asyn_7faa351037, invoke, clone, state._function_code(unit_86eb62d5ffa7.fn_packages_client_web_src_boot_ts_t2p_asyn_7faa351037), (state, capture0,))
        value_53 = value_50(value_49)
        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_47, value_53, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_2509be6aa2 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_2509be6aa2(state, local_t2p_l188_42f5e9db0d_0, local_t2p_l189_8a5c294126_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_2509be6aa2"
    if not _by_value:
        local_t2p_l188_42f5e9db0d_0 = local_t2p_l188_42f5e9db0d_0._value if not local_t2p_l188_42f5e9db0d_0._state else local_t2p_l188_42f5e9db0d_0.get()
        local_t2p_l189_8a5c294126_1 = local_t2p_l189_8a5c294126_1._value if not local_t2p_l189_8a5c294126_1._state else local_t2p_l189_8a5c294126_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_2509be6aa2, unit_6dba4ea30aa8, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_2509be6aa2:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_1 as unit_6dba4ea30aa8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_2509be6aa2 = True
    try:
        value_3 = local_t2p_l189_8a5c294126_1
        value_4 = local_t2p_l189_8a5c294126_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l188_42f5e9db0d_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_6dba4ea30aa8.fn_packages_client_web_src_boot_ts_t2p_asyn_6c0bb5ddbc(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_6dba4ea30aa8.fn_packages_client_web_src_boot_ts_t2p_asyn_6c0bb5ddbc, invoke, clone, state._function_code(unit_6dba4ea30aa8.fn_packages_client_web_src_boot_ts_t2p_asyn_6c0bb5ddbc), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_call_9680df8c91 = False
def fn_packages_client_web_src_boot_ts_t2p_call_9680df8c91(state, local_t2p_l255_f3b5395029_0, local_t2p_l256_f6bd75e590_1, local_t2p_l257_5f50f1db47_2, local_t2p_l258_e93f55970c_3, local_t2p_l259_a965fa378c_4, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_call_9680df8c91"
    if not _by_value:
        local_t2p_l255_f3b5395029_0 = local_t2p_l255_f3b5395029_0._value if not local_t2p_l255_f3b5395029_0._state else local_t2p_l255_f3b5395029_0.get()
        local_t2p_l256_f6bd75e590_1 = local_t2p_l256_f6bd75e590_1._value if not local_t2p_l256_f6bd75e590_1._state else local_t2p_l256_f6bd75e590_1.get()
        local_t2p_l257_5f50f1db47_2 = local_t2p_l257_5f50f1db47_2._value if not local_t2p_l257_5f50f1db47_2._state else local_t2p_l257_5f50f1db47_2.get()
        local_t2p_l259_a965fa378c_4 = local_t2p_l259_a965fa378c_4._value if not local_t2p_l259_a965fa378c_4._state else local_t2p_l259_a965fa378c_4.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_call_9680df8c91, unit_51fda80c043a, unit_6dba4ea30aa8
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_call_9680df8c91:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_1 as unit_6dba4ea30aa8
        _linked_fn_packages_client_web_src_boot_ts_t2p_call_9680df8c91 = True
    try:
        value_6 = local_t2p_l255_f3b5395029_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l259_a965fa378c_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l256_f6bd75e590_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l257_5f50f1db47_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l259_a965fa378c_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = unit_6dba4ea30aa8.fn_packages_client_web_src_boot_ts_t2p_fn_5_41e20b769e(state, value_7, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value
