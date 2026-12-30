# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_7c82263a58 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_7c82263a58(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_7c82263a58"
    if not _by_value:
        local_t2p_l12_ce5cecb714_0 = local_t2p_l12_ce5cecb714_0._value if not local_t2p_l12_ce5cecb714_0._state else local_t2p_l12_ce5cecb714_0.get()
        local_t2p_l13_7c5e0b83ce_1 = local_t2p_l13_7c5e0b83ce_1._value if not local_t2p_l13_7c5e0b83ce_1._state else local_t2p_l13_7c5e0b83ce_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_7c82263a58, unit_86eb62d5ffa7, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_7c82263a58:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_8 as unit_86eb62d5ffa7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_7c82263a58 = True
    try:
        value_3 = local_t2p_l13_7c5e0b83ce_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "onFailure_2099", True)
        value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_6 = local_t2p_l13_7c5e0b83ce_1
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "reason_4884", True)
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_8], 1)
        local_t2p_l14_1e0578a88a_9 = _Cell(value_9)
        value_11 = local_t2p_l14_1e0578a88a_9
        value_12 = value_11
        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_4, value_5, value_12, "onFailure", True, True)
        value_14 = local_t2p_l13_7c5e0b83ce_1
        value_15 = local_t2p_l12_ce5cecb714_0
        value_16 = _Cell(value_15)
        def value_17(capture0):
            def invoke(argument1):
                return unit_86eb62d5ffa7.fn_packages_client_web_src_boot_ts_t2p_asyn_7faa351037(state, capture0, _Cell(argument1))
            def clone():
                value_18 = capture0._value if not capture0._state else capture0.get()
                value_19 = _Cell(value_18)
                return value_17(value_19)
            return _Function(unit_86eb62d5ffa7.fn_packages_client_web_src_boot_ts_t2p_asyn_7faa351037, invoke, clone, state._function_code(unit_86eb62d5ffa7.fn_packages_client_web_src_boot_ts_t2p_asyn_7faa351037), (state, capture0,))
        value_20 = value_17(value_16)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_d22d8721c9 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_d22d8721c9(state, local_t2p_l22_ac72df1520_0, local_t2p_l23_70c7383ef8_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_d22d8721c9"
    if not _by_value:
        local_t2p_l22_ac72df1520_0 = local_t2p_l22_ac72df1520_0._value if not local_t2p_l22_ac72df1520_0._state else local_t2p_l22_ac72df1520_0.get()
        local_t2p_l23_70c7383ef8_1 = local_t2p_l23_70c7383ef8_1._value if not local_t2p_l23_70c7383ef8_1._state else local_t2p_l23_70c7383ef8_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_d22d8721c9, unit_4312bb1193ed, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_d22d8721c9:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_9 as unit_4312bb1193ed
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_d22d8721c9 = True
    try:
        value_3 = local_t2p_l23_70c7383ef8_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l23_70c7383ef8_1
            value_7 = local_t2p_l22_ac72df1520_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return fn_packages_client_web_src_boot_ts_t2p_asyn_7c82263a58(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(fn_packages_client_web_src_boot_ts_t2p_asyn_7c82263a58, invoke, clone, state._function_code(fn_packages_client_web_src_boot_ts_t2p_asyn_7c82263a58), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l23_70c7383ef8_1
            value_15 = local_t2p_l22_ac72df1520_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_4312bb1193ed.fn_packages_client_web_src_boot_ts_t2p_asyn_9f780a306a(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_4312bb1193ed.fn_packages_client_web_src_boot_ts_t2p_asyn_9f780a306a, invoke, clone, state._function_code(unit_4312bb1193ed.fn_packages_client_web_src_boot_ts_t2p_asyn_9f780a306a), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_2766dd443e = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_2766dd443e(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_2766dd443e"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_0 = local_t2p_l34_ff37ecc8ca_0._value if not local_t2p_l34_ff37ecc8ca_0._state else local_t2p_l34_ff37ecc8ca_0.get()
        local_t2p_l35_b2aa569bbd_1 = local_t2p_l35_b2aa569bbd_1._value if not local_t2p_l35_b2aa569bbd_1._state else local_t2p_l35_b2aa569bbd_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_2766dd443e, unit_97fa23a61177, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_2766dd443e:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_2 as unit_97fa23a61177
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_2766dd443e = True
    try:
        value_3 = local_t2p_l35_b2aa569bbd_1
        value_4 = local_t2p_l35_b2aa569bbd_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "reason_4884", value_5, True)
        value_7 = local_t2p_l35_b2aa569bbd_1
        value_8 = local_t2p_l34_ff37ecc8ca_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_97fa23a61177.fn_packages_client_web_src_boot_ts_t2p_asyn_3a90143847(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_97fa23a61177.fn_packages_client_web_src_boot_ts_t2p_asyn_3a90143847, invoke, clone, state._function_code(unit_97fa23a61177.fn_packages_client_web_src_boot_ts_t2p_asyn_3a90143847), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_a96b13f74e = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_a96b13f74e(state, local_t2p_l93_bae8f70828_0, local_t2p_l94_457d2acd90_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_a96b13f74e"
    if not _by_value:
        local_t2p_l93_bae8f70828_0 = local_t2p_l93_bae8f70828_0._value if not local_t2p_l93_bae8f70828_0._state else local_t2p_l93_bae8f70828_0.get()
        local_t2p_l94_457d2acd90_1 = local_t2p_l94_457d2acd90_1._value if not local_t2p_l94_457d2acd90_1._state else local_t2p_l94_457d2acd90_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_a96b13f74e, unit_a28d0c353178, unit_de94e0138970
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_a96b13f74e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_6 as unit_de94e0138970
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_a96b13f74e = True
    try:
        value_3 = local_t2p_l94_457d2acd90_1
        value_4 = local_t2p_l94_457d2acd90_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "prefetching_3918", value_5, True)
        value_7 = local_t2p_l94_457d2acd90_1
        value_8 = local_t2p_l93_bae8f70828_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_asyn_c4bba81b92(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_asyn_c4bba81b92, invoke, clone, state._function_code(unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_asyn_c4bba81b92), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_8c50a93710 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_8c50a93710(state, local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_8c50a93710"
    if not _by_value:
        local_t2p_l155_a896252f35_0 = local_t2p_l155_a896252f35_0._value if not local_t2p_l155_a896252f35_0._state else local_t2p_l155_a896252f35_0.get()
        local_t2p_l156_cfe87aebb9_1 = local_t2p_l156_cfe87aebb9_1._value if not local_t2p_l156_cfe87aebb9_1._state else local_t2p_l156_cfe87aebb9_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_8c50a93710, unit_a28d0c353178, unit_cddec741b7ca
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_8c50a93710:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_e as unit_cddec741b7ca
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_8c50a93710 = True
    try:
        value_3 = local_t2p_l156_cfe87aebb9_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "win_2755", "win", False, True)
        value_5 = local_t2p_l156_cfe87aebb9_1
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "moduleLoader_2797", "moduleLoader", False, True)
        value_7 = local_t2p_l156_cfe87aebb9_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_7, "transport_3349", "transport", False, True)
        value_9 = local_t2p_l156_cfe87aebb9_1
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_9, "modules_3508", "modules", False, True)
        value_11 = local_t2p_l156_cfe87aebb9_1
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_11, "prefetching_3918", "prefetching", False, True)
        value_13 = local_t2p_l156_cfe87aebb9_1
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_13, "ctx_3980", "ctx", False, True)
        value_15 = local_t2p_l156_cfe87aebb9_1
        value_16 = local_t2p_l155_a896252f35_0
        value_17 = _Cell(value_16)
        def value_18(capture0):
            def invoke(argument1):
                return unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_f8048b86f7(state, capture0, _Cell(argument1))
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _Cell(value_19)
                return value_18(value_20)
            return _Function(unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_f8048b86f7, invoke, clone, state._function_code(unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_asyn_f8048b86f7), (state, capture0,))
        value_21 = value_18(value_17)
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_21, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_6ea06b70ac = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_6ea06b70ac(state, local_t2p_l248_babe08786a_0, local_t2p_l249_fdaedc4341_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_6ea06b70ac"
    if not _by_value:
        local_t2p_l248_babe08786a_0 = local_t2p_l248_babe08786a_0._value if not local_t2p_l248_babe08786a_0._state else local_t2p_l248_babe08786a_0.get()
        local_t2p_l249_fdaedc4341_1 = local_t2p_l249_fdaedc4341_1._value if not local_t2p_l249_fdaedc4341_1._state else local_t2p_l249_fdaedc4341_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_6ea06b70ac, unit_a28d0c353178, unit_b90ca878708d
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_6ea06b70ac:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_f as unit_b90ca878708d
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_6ea06b70ac = True
    try:
        value_3 = local_t2p_l249_fdaedc4341_1
        value_4 = local_t2p_l249_fdaedc4341_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l248_babe08786a_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_45760d391a(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_45760d391a, invoke, clone, state._function_code(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_45760d391a), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value
