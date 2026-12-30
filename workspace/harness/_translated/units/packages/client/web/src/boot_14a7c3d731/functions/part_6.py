# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_ts_t2p_modu_02f0cb9b4a = False
def fn_packages_client_web_src_boot_ts_t2p_modu_02f0cb9b4a(state):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_modu_02f0cb9b4a"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_modu_02f0cb9b4a, unit_570d2b67ab79
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_modu_02f0cb9b4a:
        from harness._translated.units.packages.client.web.src import boot_page_ac95f76a67 as unit_570d2b67ab79
        _linked_fn_packages_client_web_src_boot_ts_t2p_modu_02f0cb9b4a = True
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_boot_page_ts_t2p_d51c61a568
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_packages_client_web_src_boot_ts_t2p_modu_8d4d2a7262 = False
def fn_packages_client_web_src_boot_ts_t2p_modu_8d4d2a7262(state):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_modu_8d4d2a7262"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_modu_8d4d2a7262, unit_f7c13dabac4e
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_modu_8d4d2a7262:
        from harness._translated.units.packages.client.web.src.window_drag import recall_cc8d3fc9ae as unit_f7c13dabac4e
        _linked_fn_packages_client_web_src_boot_ts_t2p_modu_8d4d2a7262 = True
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_window_drag_reca_e7ab97e7f0
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_packages_client_web_src_boot_ts_t2p_fn_4_85efb9ffe3 = False
def fn_packages_client_web_src_boot_ts_t2p_fn_4_85efb9ffe3(state, local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2, local_t2p_l55_88de113ff7_3, local_t2p_l56_3eec12e389_4, local_t2p_l57_b6d032597d_5, local_t2p_l58_6c79e4146d_6, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_fn_4_85efb9ffe3"
    if not _by_value:
        local_t2p_l53_5fc9cb59f5_1 = local_t2p_l53_5fc9cb59f5_1._value if not local_t2p_l53_5fc9cb59f5_1._state else local_t2p_l53_5fc9cb59f5_1.get()
        local_t2p_l57_b6d032597d_5 = local_t2p_l57_b6d032597d_5._value if not local_t2p_l57_b6d032597d_5._state else local_t2p_l57_b6d032597d_5.get()
        local_t2p_l58_6c79e4146d_6 = local_t2p_l58_6c79e4146d_6._value if not local_t2p_l58_6c79e4146d_6._state else local_t2p_l58_6c79e4146d_6.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_fn_4_85efb9ffe3, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_fn_4_85efb9ffe3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_ts_t2p_fn_4_85efb9ffe3 = True
    try:
        value_8 = local_t2p_l58_6c79e4146d_6
        value_9 = "failed"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = not (value_11)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            value_16 = local_t2p_l53_5fc9cb59f5_1
            value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "page", True)
            local_t2p_l59_1390630493_17 = value_17
            value_19 = local_t2p_l59_1390630493_17
            value_20 = "setState"
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
            value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
            local_t2p_l60_9f8a8b22eb_22 = value_22
            value_24 = local_t2p_l59_1390630493_17
            value_25 = local_t2p_l60_9f8a8b22eb_22
            value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
            local_t2p_l61_2f58a2b6a6_26 = value_26
            value_28 = local_t2p_l61_2f58a2b6a6_26
            value_29 = local_t2p_l59_1390630493_17
            value_30 = local_t2p_l60_9f8a8b22eb_22
            value_31 = local_t2p_l57_b6d032597d_5
            value_32 = _Cell(value_31)
            value_33 = local_t2p_l58_6c79e4146d_6
            value_34 = _Cell(value_33)
            value_35 = _Vector([value_32, value_34], 2)
            local_t2p_l62_b3013a9588_35 = _Cell(value_35)
            value_37 = local_t2p_l62_b3013a9588_35
            value_38 = value_37
            value_39 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_38, True)
            value_40 = value_39
        else:
            pass
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_41
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_40c7b98d0b = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_40c7b98d0b(state, local_t2p_l75_8904cfc5f1_0, local_t2p_l76_7abea40ec6_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_40c7b98d0b"
    if not _by_value:
        local_t2p_l75_8904cfc5f1_0 = local_t2p_l75_8904cfc5f1_0._value if not local_t2p_l75_8904cfc5f1_0._state else local_t2p_l75_8904cfc5f1_0.get()
        local_t2p_l76_7abea40ec6_1 = local_t2p_l76_7abea40ec6_1._value if not local_t2p_l76_7abea40ec6_1._state else local_t2p_l76_7abea40ec6_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_40c7b98d0b, unit_86eb62d5ffa7, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_40c7b98d0b:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_8 as unit_86eb62d5ffa7
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_40c7b98d0b = True
    try:
        value_3 = local_t2p_l76_7abea40ec6_1
        value_4 = local_t2p_l76_7abea40ec6_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "prefetching_3918", True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_5, True)
        value_7 = local_t2p_l76_7abea40ec6_1
        value_8 = local_t2p_l75_8904cfc5f1_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_86eb62d5ffa7.fn_packages_client_web_src_boot_ts_t2p_asyn_7651854974(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_86eb62d5ffa7.fn_packages_client_web_src_boot_ts_t2p_asyn_7651854974, invoke, clone, state._function_code(unit_86eb62d5ffa7.fn_packages_client_web_src_boot_ts_t2p_asyn_7651854974), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_c4bba81b92 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_c4bba81b92(state, local_t2p_l90_7eadb0def4_0, local_t2p_l91_73f9084c56_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_c4bba81b92"
    if not _by_value:
        local_t2p_l90_7eadb0def4_0 = local_t2p_l90_7eadb0def4_0._value if not local_t2p_l90_7eadb0def4_0._state else local_t2p_l90_7eadb0def4_0.get()
        local_t2p_l91_73f9084c56_1 = local_t2p_l91_73f9084c56_1._value if not local_t2p_l91_73f9084c56_1._state else local_t2p_l91_73f9084c56_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_c4bba81b92, unit_4dbcdaf8949f, unit_5f1acd6a945c, unit_73e301235121, unit_8708833b1cd3, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_c4bba81b92:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_a as unit_4dbcdaf8949f
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.vendor.cordis.src import index_f603e153a4 as unit_8708833b1cd3
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_c4bba81b92 = True
    try:
        value_3 = local_t2p_l91_73f9084c56_1
        value_4 = state.global_vendor_cordis_src_index_ts_t2p_module_re_27b59e2664
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_4, "Context", "Context", True)
        value_6 = _Vector([], 0)
        local_t2p_l92_887e886a3b_6 = _Cell(value_6)
        value_8 = local_t2p_l92_887e886a3b_6
        value_9 = value_8
        value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_5, value_9, True)
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_10, True)
        value_12 = local_t2p_l91_73f9084c56_1
        value_13 = local_t2p_l90_7eadb0def4_0
        value_14 = _Cell(value_13)
        def value_15(capture0):
            def invoke(argument1):
                return unit_4dbcdaf8949f.fn_packages_client_web_src_boot_ts_t2p_asyn_9f9929f6eb(state, capture0, _Cell(argument1))
            def clone():
                value_16 = capture0._value if not capture0._state else capture0.get()
                value_17 = _Cell(value_16)
                return value_15(value_17)
            return _Function(unit_4dbcdaf8949f.fn_packages_client_web_src_boot_ts_t2p_asyn_9f9929f6eb, invoke, clone, state._function_code(unit_4dbcdaf8949f.fn_packages_client_web_src_boot_ts_t2p_asyn_9f9929f6eb), (state, capture0,))
        value_18 = value_15(value_14)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_c71af54cde = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_c71af54cde(state, local_t2p_l148_6d4368a803_0, local_t2p_l149_a3697c3e83_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_c71af54cde"
    if not _by_value:
        local_t2p_l148_6d4368a803_0 = local_t2p_l148_6d4368a803_0._value if not local_t2p_l148_6d4368a803_0._state else local_t2p_l148_6d4368a803_0.get()
        local_t2p_l149_a3697c3e83_1 = local_t2p_l149_a3697c3e83_1._value if not local_t2p_l149_a3697c3e83_1._state else local_t2p_l149_a3697c3e83_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_c71af54cde, unit_9cf40e83cb9a, unit_a28d0c353178, unit_fd3dd3c1d566
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_c71af54cde:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_c as unit_fd3dd3c1d566
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_c71af54cde = True
    try:
        value_3 = local_t2p_l149_a3697c3e83_1
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "globalThis", True, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_4, True)
        value_6 = local_t2p_l149_a3697c3e83_1
        value_7 = local_t2p_l148_6d4368a803_0
        value_8 = _Cell(value_7)
        def value_9(capture0):
            def invoke(argument1):
                return unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_asyn_a0952196c4(state, capture0, _Cell(argument1))
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _Cell(value_10)
                return value_9(value_11)
            return _Function(unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_asyn_a0952196c4, invoke, clone, state._function_code(unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_asyn_a0952196c4), (state, capture0,))
        value_12 = value_9(value_8)
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_05141864c4 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_05141864c4(state, local_t2p_l174_40543aba3e_0, local_t2p_l175_9a4619eb6b_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_05141864c4"
    if not _by_value:
        local_t2p_l175_9a4619eb6b_1 = local_t2p_l175_9a4619eb6b_1._value if not local_t2p_l175_9a4619eb6b_1._state else local_t2p_l175_9a4619eb6b_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_05141864c4, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_05141864c4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_05141864c4 = True
    try:
        value_3 = local_t2p_l175_9a4619eb6b_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc(state, value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_19ab4ed2f4 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_19ab4ed2f4(state, local_t2p_l201_6cec617665_0, local_t2p_l202_29620d5fd4_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_19ab4ed2f4"
    if not _by_value:
        local_t2p_l201_6cec617665_0 = local_t2p_l201_6cec617665_0._value if not local_t2p_l201_6cec617665_0._state else local_t2p_l201_6cec617665_0.get()
        local_t2p_l202_29620d5fd4_1 = local_t2p_l202_29620d5fd4_1._value if not local_t2p_l202_29620d5fd4_1._state else local_t2p_l202_29620d5fd4_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_19ab4ed2f4, unit_6dba4ea30aa8, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_19ab4ed2f4:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_1 as unit_6dba4ea30aa8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_19ab4ed2f4 = True
    try:
        value_3 = local_t2p_l202_29620d5fd4_1
        value_4 = local_t2p_l201_6cec617665_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_6dba4ea30aa8.fn_packages_client_web_src_boot_ts_t2p_asyn_4d4829db68(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_6dba4ea30aa8.fn_packages_client_web_src_boot_ts_t2p_asyn_4d4829db68, invoke, clone, state._function_code(unit_6dba4ea30aa8.fn_packages_client_web_src_boot_ts_t2p_asyn_4d4829db68), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_fn_5_7ba1776458 = False
def fn_packages_client_web_src_boot_ts_t2p_fn_5_7ba1776458(state, local_t2p_l260_14554628c3_0, local_t2p_l261_2cf8e99793_1, local_t2p_l262_1a84a42345_2, local_t2p_l263_8a9df07565_3, local_t2p_l264_f5e4a8caf5_4):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_fn_5_7ba1776458"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_fn_5_7ba1776458, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_fn_5_7ba1776458:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_ts_t2p_fn_5_7ba1776458 = True
    _leaf_result = None
    value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
    _leaf_result = value_6
    return _leaf_result

_linked_fn_packages_client_web_src_boot_ts_t2p_fn_5_b5e01e26ee = False
def fn_packages_client_web_src_boot_ts_t2p_fn_5_b5e01e26ee(state, local_t2p_l270_e75ef8568a_0, local_t2p_l271_bf8de92c10_1, local_t2p_l272_de3e04135b_2, local_t2p_l273_599ca134c8_3, local_t2p_l274_814c01004e_4, local_t2p_l275_13f950b6f8_5, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_fn_5_b5e01e26ee"
    if not _by_value:
        local_t2p_l270_e75ef8568a_0 = local_t2p_l270_e75ef8568a_0._value if not local_t2p_l270_e75ef8568a_0._state else local_t2p_l270_e75ef8568a_0.get()
        local_t2p_l271_bf8de92c10_1 = local_t2p_l271_bf8de92c10_1._value if not local_t2p_l271_bf8de92c10_1._state else local_t2p_l271_bf8de92c10_1.get()
        local_t2p_l275_13f950b6f8_5 = local_t2p_l275_13f950b6f8_5._value if not local_t2p_l275_13f950b6f8_5._state else local_t2p_l275_13f950b6f8_5.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_fn_5_b5e01e26ee, unit_51fda80c043a, unit_7b3fe7ddb961, unit_97fa23a61177, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_fn_5_b5e01e26ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_2 as unit_97fa23a61177
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_ts_t2p_fn_5_b5e01e26ee = True
    try:
        value_7 = local_t2p_l271_bf8de92c10_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        local_t2p_l276_55f02fefb6_8 = value_8
        value_10 = local_t2p_l276_55f02fefb6_8
        value_11 = "prefetch"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l277_0aa4415d08_13 = value_13
        value_15 = local_t2p_l276_55f02fefb6_8
        value_16 = local_t2p_l277_0aa4415d08_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l278_ed361bf816_17 = value_17
        value_19 = local_t2p_l278_ed361bf816_17
        value_20 = local_t2p_l276_55f02fefb6_8
        value_21 = local_t2p_l277_0aa4415d08_13
        value_22 = local_t2p_l275_13f950b6f8_5
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "id", True)
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l279_6d31a1df08_25 = _Cell(value_25)
        value_27 = local_t2p_l279_6d31a1df08_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_28, True)
        value_30 = value_29
        local_t2p_l280_ccb2842d97_30 = value_30
        value_32 = local_t2p_l280_ccb2842d97_30
        value_33 = "catch"
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
        value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_32, value_34, True)
        local_t2p_l281_864fd093f5_35 = value_35
        value_37 = local_t2p_l280_ccb2842d97_30
        value_38 = local_t2p_l281_864fd093f5_35
        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_37, value_38, True)
        local_t2p_l282_eccd916f33_39 = value_39
        value_41 = local_t2p_l282_eccd916f33_39
        value_42 = local_t2p_l280_ccb2842d97_30
        value_43 = local_t2p_l281_864fd093f5_35
        value_44 = local_t2p_l270_e75ef8568a_0
        value_45 = _Cell(value_44)
        def value_46(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_97fa23a61177.fn_packages_client_web_src_boot_ts_t2p_call_ad53a1b6e1(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_47 = capture0._value if not capture0._state else capture0.get()
                value_48 = _Cell(value_47)
                return value_46(value_48)
            return _Function(unit_97fa23a61177.fn_packages_client_web_src_boot_ts_t2p_call_ad53a1b6e1, invoke, clone, state._function_code(unit_97fa23a61177.fn_packages_client_web_src_boot_ts_t2p_call_ad53a1b6e1), (state, capture0,))
        value_49 = value_46(value_45)
        value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_49, True)
        value_51 = _Cell(value_50)
        value_52 = _Vector([value_51], 1)
        local_t2p_l283_a60f7df81f_52 = _Cell(value_52)
        value_54 = local_t2p_l283_a60f7df81f_52
        value_55 = value_54
        value_56 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_41, value_42, value_43, value_55, True)
        value_57 = value_56
        return value_57
        return None
    except _Return as returned:
        return returned.value
