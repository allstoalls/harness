# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_a7e2b6bc90 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_a7e2b6bc90(state, local_t2p_l77_93acd82ba8_0, local_t2p_l78_74f2c69a00_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_a7e2b6bc90"
    if not _by_value:
        local_t2p_l77_93acd82ba8_0 = local_t2p_l77_93acd82ba8_0._value if not local_t2p_l77_93acd82ba8_0._state else local_t2p_l77_93acd82ba8_0.get()
        local_t2p_l78_74f2c69a00_1 = local_t2p_l78_74f2c69a00_1._value if not local_t2p_l78_74f2c69a00_1._state else local_t2p_l78_74f2c69a00_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_a7e2b6bc90, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de94e0138970
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_a7e2b6bc90:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_6 as unit_de94e0138970
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_a7e2b6bc90 = True
    try:
        value_3 = local_t2p_l78_74f2c69a00_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "page", True)
        local_t2p_l79_e582939d8a_5 = value_5
        value_7 = local_t2p_l79_e582939d8a_5
        value_8 = "setTotal"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l80_57d75c6e32_10 = value_10
        value_12 = local_t2p_l79_e582939d8a_5
        value_13 = local_t2p_l80_57d75c6e32_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l81_ac80d6242e_14 = value_14
        value_16 = local_t2p_l81_ac80d6242e_14
        value_17 = local_t2p_l79_e582939d8a_5
        value_18 = local_t2p_l80_57d75c6e32_10
        value_19 = local_t2p_l78_74f2c69a00_1
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_19, True)
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "manifest", True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "plugins", True)
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "length", True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l82_620cd159b2_25 = _Cell(value_25)
        value_27 = local_t2p_l82_620cd159b2_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_28, True)
        value_30 = value_29
        value_31 = local_t2p_l78_74f2c69a00_1
        value_32 = local_t2p_l77_93acd82ba8_0
        value_33 = _Cell(value_32)
        def value_34(capture0):
            def invoke(argument1):
                return unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_asyn_40c7b98d0b(state, capture0, _Cell(argument1))
            def clone():
                value_35 = capture0._value if not capture0._state else capture0.get()
                value_36 = _Cell(value_35)
                return value_34(value_36)
            return _Function(unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_asyn_40c7b98d0b, invoke, clone, state._function_code(unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_asyn_40c7b98d0b), (state, capture0,))
        value_37 = value_34(value_33)
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_31, value_37, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_7574ec9d51 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_7574ec9d51(state, local_t2p_l211_804722c2e7_0, local_t2p_l212_c44a312e45_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_7574ec9d51"
    if not _by_value:
        local_t2p_l211_804722c2e7_0 = local_t2p_l211_804722c2e7_0._value if not local_t2p_l211_804722c2e7_0._state else local_t2p_l211_804722c2e7_0.get()
        local_t2p_l212_c44a312e45_1 = local_t2p_l212_c44a312e45_1._value if not local_t2p_l212_c44a312e45_1._state else local_t2p_l212_c44a312e45_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_7574ec9d51, unit_4dbcdaf8949f, unit_a28d0c353178, unit_a3f5c78ce292, unit_f1f35b87b8a3
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_7574ec9d51:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_a as unit_4dbcdaf8949f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_b as unit_f1f35b87b8a3
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_7574ec9d51 = True
    try:
        value_3 = local_t2p_l212_c44a312e45_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l212_c44a312e45_1
            value_7 = local_t2p_l211_804722c2e7_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_4dbcdaf8949f.fn_packages_client_web_src_boot_ts_t2p_asyn_496ef3051e(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_4dbcdaf8949f.fn_packages_client_web_src_boot_ts_t2p_asyn_496ef3051e, invoke, clone, state._function_code(unit_4dbcdaf8949f.fn_packages_client_web_src_boot_ts_t2p_asyn_496ef3051e), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l212_c44a312e45_1
            value_15 = local_t2p_l211_804722c2e7_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_298c30374d(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_298c30374d, invoke, clone, state._function_code(unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_298c30374d), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_8729da886a = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_8729da886a(state, local_t2p_l213_82c75efeee_0, local_t2p_l214_0cab2ba1c0_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_8729da886a"
    if not _by_value:
        local_t2p_l213_82c75efeee_0 = local_t2p_l213_82c75efeee_0._value if not local_t2p_l213_82c75efeee_0._state else local_t2p_l213_82c75efeee_0.get()
        local_t2p_l214_0cab2ba1c0_1 = local_t2p_l214_0cab2ba1c0_1._value if not local_t2p_l214_0cab2ba1c0_1._state else local_t2p_l214_0cab2ba1c0_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_8729da886a, unit_9cf40e83cb9a, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_8729da886a:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_8729da886a = True
    try:
        value_3 = local_t2p_l214_0cab2ba1c0_1
        value_4 = local_t2p_l214_0cab2ba1c0_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "ctx_5261", True)
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_5, value_6, True)
        value_8 = not (value_7)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_10, True)
        value_12 = local_t2p_l214_0cab2ba1c0_1
        value_13 = local_t2p_l213_82c75efeee_0
        value_14 = _Cell(value_13)
        def value_15(capture0):
            def invoke(argument1):
                return fn_packages_client_web_src_boot_ts_t2p_asyn_7574ec9d51(state, capture0, _Cell(argument1))
            def clone():
                value_16 = capture0._value if not capture0._state else capture0.get()
                value_17 = _Cell(value_16)
                return value_15(value_17)
            return _Function(fn_packages_client_web_src_boot_ts_t2p_asyn_7574ec9d51, invoke, clone, state._function_code(fn_packages_client_web_src_boot_ts_t2p_asyn_7574ec9d51), (state, capture0,))
        value_18 = value_15(value_14)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_18, True)
        return None
    except _Return as returned:
        return returned.value
