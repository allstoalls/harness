# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_client_ts_t_6388358fe3 = False
def fn_packages_client_web_src_boot_client_ts_t_6388358fe3(state, local_t2p_l36_817f2a98e4_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_6388358fe3"
    if not _by_value:
        local_t2p_l36_817f2a98e4_0 = local_t2p_l36_817f2a98e4_0._value if not local_t2p_l36_817f2a98e4_0._state else local_t2p_l36_817f2a98e4_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_6388358fe3, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_cfff9b7372dd, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_6388358fe3:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_f as unit_cfff9b7372dd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_6388358fe3 = True
    try:
        value_2 = local_t2p_l36_817f2a98e4_0
        value_3 = local_t2p_l36_817f2a98e4_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "entry_3019", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "fiber", True)
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_5, value_6, True)
        value_8 = value_7
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_8,))
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_9, True)
        value_11 = local_t2p_l36_817f2a98e4_0
        def value_12():
            def invoke(argument0):
                return unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_b533ddb899(state, _Cell(argument0))
            def clone():
                return value_12()
            return _Function(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_b533ddb899, invoke, clone, state._function_code(unit_cfff9b7372dd.fn_packages_client_web_src_boot_client_ts_t_b533ddb899), (state, ))
        value_13 = value_12()
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_bd1200b1b1 = False
def fn_packages_client_web_src_boot_client_ts_t_bd1200b1b1(state, local_t2p_l41_2e65edf862_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_bd1200b1b1"
    if not _by_value:
        local_t2p_l41_2e65edf862_0 = local_t2p_l41_2e65edf862_0._value if not local_t2p_l41_2e65edf862_0._state else local_t2p_l41_2e65edf862_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_bd1200b1b1, unit_a28d0c353178, unit_e1a6172a35cc
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_bd1200b1b1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        _linked_fn_packages_client_web_src_boot_client_ts_t_bd1200b1b1 = True
    try:
        value_2 = local_t2p_l41_2e65edf862_0
        value_3 = local_t2p_l41_2e65edf862_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_2, value_4, "", True)
        value_6 = local_t2p_l41_2e65edf862_0
        def value_7():
            def invoke(argument0):
                return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_13dfadf3af(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_13dfadf3af, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_13dfadf3af), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_1d3a158cab = False
def fn_packages_client_web_src_boot_client_ts_t_1d3a158cab(state, local_t2p_l117_eddef7ff3e_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_1d3a158cab"
    if not _by_value:
        local_t2p_l117_eddef7ff3e_0 = local_t2p_l117_eddef7ff3e_0._value if not local_t2p_l117_eddef7ff3e_0._state else local_t2p_l117_eddef7ff3e_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_1d3a158cab, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_cd5b24ca1017
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_1d3a158cab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_9 as unit_cd5b24ca1017
        _linked_fn_packages_client_web_src_boot_client_ts_t_1d3a158cab = True
    try:
        value_2 = local_t2p_l117_eddef7ff3e_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_2, True)
        value_4 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_3, True)
        local_t2p_l118_0f6ac37989_4 = value_4
        value_6 = local_t2p_l117_eddef7ff3e_0
        value_7 = local_t2p_l118_0f6ac37989_4
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncArgument_8269____5a30abf791(state, value_6, "@t2:async:2486:2517:excludedKeys", value_7, True)
        value_9 = local_t2p_l117_eddef7ff3e_0
        value_10 = local_t2p_l117_eddef7ff3e_0
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_10, "@t2:async:2486:2517:objectPattern", True)
        value_12 = local_t2p_l118_0f6ac37989_4
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_9, value_13, True)
        value_15 = local_t2p_l117_eddef7ff3e_0
        def value_16():
            def invoke(argument0):
                return unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_83e82b89e0(state, _Cell(argument0))
            def clone():
                return value_16()
            return _Function(unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_83e82b89e0, invoke, clone, state._function_code(unit_cd5b24ca1017.fn_packages_client_web_src_boot_client_ts_t_83e82b89e0), (state, ))
        value_17 = value_16()
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_17, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_92234da84a = False
def fn_packages_client_web_src_boot_client_ts_t_92234da84a(state, local_t2p_l122_6062ad4e09_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_92234da84a"
    if not _by_value:
        local_t2p_l122_6062ad4e09_0 = local_t2p_l122_6062ad4e09_0._value if not local_t2p_l122_6062ad4e09_0._state else local_t2p_l122_6062ad4e09_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_92234da84a, unit_a28d0c353178, unit_d2858cf93062
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_92234da84a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_4 as unit_d2858cf93062
        _linked_fn_packages_client_web_src_boot_client_ts_t_92234da84a = True
    try:
        value_2 = local_t2p_l122_6062ad4e09_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_2, "ctx_2488", "ctx", False, True)
        value_4 = local_t2p_l122_6062ad4e09_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_4, "manifest_2493", "manifest", False, True)
        value_6 = local_t2p_l122_6062ad4e09_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_6, "onEntryState_2503", "onEntryState", False, True)
        value_8 = local_t2p_l122_6062ad4e09_0
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_8, "loader_2560", "loader", False, True)
        value_10 = local_t2p_l122_6062ad4e09_0
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_10, "rows_2848", "rows", False, True)
        value_12 = local_t2p_l122_6062ad4e09_0
        def value_13():
            def invoke(argument0):
                return unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_aaab782eeb(state, _Cell(argument0))
            def clone():
                return value_13()
            return _Function(unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_aaab782eeb, invoke, clone, state._function_code(unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_aaab782eeb), (state, ))
        value_14 = value_13()
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_127c9d179d = False
def fn_packages_client_web_src_boot_client_ts_t_127c9d179d(state, local_t2p_l164_eedf7b2887_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_127c9d179d"
    if not _by_value:
        local_t2p_l164_eedf7b2887_0 = local_t2p_l164_eedf7b2887_0._value if not local_t2p_l164_eedf7b2887_0._state else local_t2p_l164_eedf7b2887_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_127c9d179d, unit_a28d0c353178, unit_ea5f73aae547
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_127c9d179d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_3 as unit_ea5f73aae547
        _linked_fn_packages_client_web_src_boot_client_ts_t_127c9d179d = True
    try:
        value_2 = local_t2p_l164_eedf7b2887_0
        value_3 = local_t2p_l164_eedf7b2887_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "lines_5697", value_4, True)
        value_6 = local_t2p_l164_eedf7b2887_0
        def value_7():
            def invoke(argument0):
                return unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_29bb56ebed(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_29bb56ebed, invoke, clone, state._function_code(unit_ea5f73aae547.fn_packages_client_web_src_boot_client_ts_t_29bb56ebed), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_b533e1f8b6 = False
def fn_packages_client_web_src_boot_client_ts_t_b533e1f8b6(state, local_t2p_l201_6cec617665_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_b533e1f8b6"
    if not _by_value:
        local_t2p_l201_6cec617665_0 = local_t2p_l201_6cec617665_0._value if not local_t2p_l201_6cec617665_0._state else local_t2p_l201_6cec617665_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_b533e1f8b6, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e1a6172a35cc, unit_f14490d39ac4
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_b533e1f8b6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_7 as unit_e1a6172a35cc
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_8 as unit_f14490d39ac4
        _linked_fn_packages_client_web_src_boot_client_ts_t_b533e1f8b6 = True
    try:
        value_2 = local_t2p_l201_6cec617665_0
        value_3 = local_t2p_l201_6cec617665_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "failures_4483", True)
        local_t2p_l202_29620d5fd4_4 = value_4
        value_6 = local_t2p_l202_29620d5fd4_4
        value_7 = "filter"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l203_4e0e49947a_9 = value_9
        value_11 = local_t2p_l202_29620d5fd4_4
        value_12 = local_t2p_l203_4e0e49947a_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l204_5d2babe075_13 = value_13
        value_15 = local_t2p_l204_5d2babe075_13
        value_16 = local_t2p_l202_29620d5fd4_4
        value_17 = local_t2p_l203_4e0e49947a_9
        value_18 = local_t2p_l201_6cec617665_0
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_18, "isRequired_5516", True)
        value_20 = _Cell(value_19)
        def value_21(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_427afa7515(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                return value_21(value_23)
            return _Function(unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_427afa7515, invoke, clone, state._function_code(unit_f14490d39ac4.fn_packages_client_web_src_boot_client_ts_t_427afa7515), (state, capture0,))
        value_24 = value_21(value_20)
        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_24, True)
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_26], 1)
        local_t2p_l205_1523613f66_27 = _Cell(value_27)
        value_29 = local_t2p_l205_1523613f66_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_30, True)
        value_32 = value_31
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "length", True)
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_33, True)
        value_35 = local_t2p_l201_6cec617665_0
        def value_36():
            def invoke(argument0):
                return unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_994bbe8413(state, _Cell(argument0))
            def clone():
                return value_36()
            return _Function(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_994bbe8413, invoke, clone, state._function_code(unit_e1a6172a35cc.fn_packages_client_web_src_boot_client_ts_t_994bbe8413), (state, ))
        value_37 = value_36()
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_35, value_37, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_6a7f39ae39 = False
def fn_packages_client_web_src_boot_client_ts_t_6a7f39ae39(state, local_t2p_l364_986e6144f4_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_6a7f39ae39"
    if not _by_value:
        local_t2p_l364_986e6144f4_0 = local_t2p_l364_986e6144f4_0._value if not local_t2p_l364_986e6144f4_0._state else local_t2p_l364_986e6144f4_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_6a7f39ae39, unit_93e4950c2289, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_6a7f39ae39:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_a as unit_93e4950c2289
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_6a7f39ae39 = True
    try:
        value_2 = local_t2p_l364_986e6144f4_0
        def value_3():
            def invoke(argument0):
                return unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_35b5fb6d70(state, _Cell(argument0))
            def clone():
                return value_3()
            return _Function(unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_35b5fb6d70, invoke, clone, state._function_code(unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_35b5fb6d70), (state, ))
        value_4 = value_3()
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_2, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_9eabadecc8 = False
def fn_packages_client_web_src_boot_client_ts_t_9eabadecc8(state):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_9eabadecc8"
    global _linked_fn_packages_client_web_src_boot_client_ts_t_9eabadecc8, unit_b302c8ce0eaa
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_9eabadecc8:
        from harness._translated.units.packages.client.web.src import boot_client_bc70d6baf0 as unit_b302c8ce0eaa
        _linked_fn_packages_client_web_src_boot_client_ts_t_9eabadecc8 = True
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_boot_client_ts_t_32a2918cad
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
