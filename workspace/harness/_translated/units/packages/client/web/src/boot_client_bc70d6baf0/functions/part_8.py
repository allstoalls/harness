# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_client_ts_t_8addfc982f = False
def fn_packages_client_web_src_boot_client_ts_t_8addfc982f(state, local_t2p_l22_ac72df1520_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_8addfc982f"
    if not _by_value:
        local_t2p_l22_ac72df1520_0 = local_t2p_l22_ac72df1520_0._value if not local_t2p_l22_ac72df1520_0._state else local_t2p_l22_ac72df1520_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_8addfc982f, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_8addfc982f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_8addfc982f = True
    try:
        value_2 = local_t2p_l22_ac72df1520_0
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_2, value_3, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_bbe47c3bda = False
def fn_packages_client_web_src_boot_client_ts_t_bbe47c3bda(state, local_t2p_l49_dfa465f779_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_bbe47c3bda"
    if not _by_value:
        local_t2p_l49_dfa465f779_0 = local_t2p_l49_dfa465f779_0._value if not local_t2p_l49_dfa465f779_0._state else local_t2p_l49_dfa465f779_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_bbe47c3bda, unit_51fda80c043a, unit_5235196eaa86, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_bbe47c3bda:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_e as unit_5235196eaa86
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_bbe47c3bda = True
    try:
        value_2 = local_t2p_l49_dfa465f779_0
        value_3 = local_t2p_l49_dfa465f779_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "options_2433", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "modules", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "entries", True)
        local_t2p_l50_a93244f920_6 = value_6
        value_8 = local_t2p_l50_a93244f920_6
        value_9 = "start"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l51_495981ac44_11 = value_11
        value_13 = local_t2p_l50_a93244f920_6
        value_14 = local_t2p_l51_495981ac44_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l52_4223434bf1_15 = value_15
        value_17 = local_t2p_l52_4223434bf1_15
        value_18 = local_t2p_l50_a93244f920_6
        value_19 = local_t2p_l51_495981ac44_11
        value_20 = local_t2p_l49_dfa465f779_0
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_20, "loader_2560", True)
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l49_dfa465f779_0
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_23, "manifest_2493", True)
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_22, value_25], 2)
        local_t2p_l53_5fc9cb59f5_26 = _Cell(value_26)
        value_28 = local_t2p_l53_5fc9cb59f5_26
        value_29 = value_28
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_29, True)
        value_31 = value_30
        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_31, True)
        value_33 = local_t2p_l49_dfa465f779_0
        def value_34():
            def invoke(argument0):
                return unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_5fb6b32942(state, _Cell(argument0))
            def clone():
                return value_34()
            return _Function(unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_5fb6b32942, invoke, clone, state._function_code(unit_5235196eaa86.fn_packages_client_web_src_boot_client_ts_t_5fb6b32942), (state, ))
        value_35 = value_34()
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_33, value_35, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_427afa7515 = False
def fn_packages_client_web_src_boot_client_ts_t_427afa7515(state, local_t2p_l196_c7afb23433_0, local_t2p_l197_205f8a75d2_1, local_t2p_l198_da5bf2b888_2, local_t2p_l199_7c77063e68_3, local_t2p_l200_41909c15b8_4, _by_value=False):
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_427afa7515"
    if not _by_value:
        local_t2p_l196_c7afb23433_0 = local_t2p_l196_c7afb23433_0._value if not local_t2p_l196_c7afb23433_0._state else local_t2p_l196_c7afb23433_0.get()
        local_t2p_l197_205f8a75d2_1 = local_t2p_l197_205f8a75d2_1._value if not local_t2p_l197_205f8a75d2_1._state else local_t2p_l197_205f8a75d2_1.get()
        local_t2p_l198_da5bf2b888_2 = local_t2p_l198_da5bf2b888_2._value if not local_t2p_l198_da5bf2b888_2._state else local_t2p_l198_da5bf2b888_2.get()
        local_t2p_l200_41909c15b8_4 = local_t2p_l200_41909c15b8_4._value if not local_t2p_l200_41909c15b8_4._state else local_t2p_l200_41909c15b8_4.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_427afa7515, unit_51fda80c043a, unit_888e6706d892
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_427afa7515:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_b as unit_888e6706d892
        _linked_fn_packages_client_web_src_boot_client_ts_t_427afa7515 = True
    try:
        value_6 = local_t2p_l196_c7afb23433_0
        value_7 = local_t2p_l200_41909c15b8_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l197_205f8a75d2_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l198_da5bf2b888_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l200_41909c15b8_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_888e6706d892.fn_packages_client_web_src_boot_client_ts_t_c1b00f112e(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_527f7bbe41 = False
def fn_packages_client_web_src_boot_client_ts_t_527f7bbe41(state, local_t2p_l206_5d7f623191_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_527f7bbe41"
    if not _by_value:
        local_t2p_l206_5d7f623191_0 = local_t2p_l206_5d7f623191_0._value if not local_t2p_l206_5d7f623191_0._state else local_t2p_l206_5d7f623191_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_527f7bbe41, unit_38893bb4b46f, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_527f7bbe41:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_c as unit_38893bb4b46f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_527f7bbe41 = True
    try:
        value_2 = local_t2p_l206_5d7f623191_0
        value_3 = local_t2p_l206_5d7f623191_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "isRequired_5516", value_4, True)
        value_6 = local_t2p_l206_5d7f623191_0
        def value_7():
            def invoke(argument0):
                return unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_b533e1f8b6(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_b533e1f8b6, invoke, clone, state._function_code(unit_38893bb4b46f.fn_packages_client_web_src_boot_client_ts_t_b533e1f8b6), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_ffef69ca2f = False
def fn_packages_client_web_src_boot_client_ts_t_ffef69ca2f(state, local_t2p_l219_02df5149c4_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_ffef69ca2f"
    if not _by_value:
        local_t2p_l219_02df5149c4_0 = local_t2p_l219_02df5149c4_0._value if not local_t2p_l219_02df5149c4_0._state else local_t2p_l219_02df5149c4_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_ffef69ca2f, unit_93e4950c2289, unit_a28d0c353178, unit_ac2a4879f67a
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_ffef69ca2f:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_a as unit_93e4950c2289
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        _linked_fn_packages_client_web_src_boot_client_ts_t_ffef69ca2f = True
    try:
        value_2 = local_t2p_l219_02df5149c4_0
        def value_3():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_9043818acd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_3()
            return _Function(unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_9043818acd, invoke, clone, state._function_code(unit_93e4950c2289.fn_packages_client_web_src_boot_client_ts_t_9043818acd), (state, ))
        value_4 = value_3()
        value_5 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "isRequired", 1.0, "", False, True, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_5, True)
        value_7 = local_t2p_l219_02df5149c4_0
        def value_8():
            def invoke(argument0):
                return fn_packages_client_web_src_boot_client_ts_t_527f7bbe41(state, _Cell(argument0))
            def clone():
                return value_8()
            return _Function(fn_packages_client_web_src_boot_client_ts_t_527f7bbe41, invoke, clone, state._function_code(fn_packages_client_web_src_boot_client_ts_t_527f7bbe41), (state, ))
        value_9 = value_8()
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_f3cbb6a66a = False
def fn_packages_client_web_src_boot_client_ts_t_f3cbb6a66a(state, local_t2p_l262_1a84a42345_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_f3cbb6a66a"
    if not _by_value:
        local_t2p_l262_1a84a42345_0 = local_t2p_l262_1a84a42345_0._value if not local_t2p_l262_1a84a42345_0._state else local_t2p_l262_1a84a42345_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_f3cbb6a66a, unit_6c5cccf173a0, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_f3cbb6a66a:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_2 as unit_6c5cccf173a0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_client_ts_t_f3cbb6a66a = True
    try:
        value_2 = local_t2p_l262_1a84a42345_0
        value_3 = local_t2p_l262_1a84a42345_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "@t2:async:5348:5402:objectLiteral", True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_2, value_4, True)
        value_6 = local_t2p_l262_1a84a42345_0
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_6, "@t2:async:5348:5402:objectLiteral", value_7, True)
        value_9 = local_t2p_l262_1a84a42345_0
        def value_10():
            def invoke(argument0):
                return unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_c6061c72f7(state, _Cell(argument0))
            def clone():
                return value_10()
            return _Function(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_c6061c72f7, invoke, clone, state._function_code(unit_6c5cccf173a0.fn_packages_client_web_src_boot_client_ts_t_c6061c72f7), (state, ))
        value_11 = value_10()
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_2576016061 = False
def fn_packages_client_web_src_boot_client_ts_t_2576016061(state, local_t2p_l291_5809a249c8_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_2576016061"
    if not _by_value:
        local_t2p_l291_5809a249c8_0 = local_t2p_l291_5809a249c8_0._value if not local_t2p_l291_5809a249c8_0._state else local_t2p_l291_5809a249c8_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_2576016061, unit_888e6706d892, unit_a28d0c353178, unit_a3f5c78ce292, unit_d2858cf93062
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_2576016061:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_b as unit_888e6706d892
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_4 as unit_d2858cf93062
        _linked_fn_packages_client_web_src_boot_client_ts_t_2576016061 = True
    try:
        value_2 = local_t2p_l291_5809a249c8_0
        value_3 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_2, True)
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_3, True)
        if value_4:
            value_5 = local_t2p_l291_5809a249c8_0
            def value_6():
                def invoke(argument0):
                    return unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_01e70fa310(state, _Cell(argument0))
                def clone():
                    return value_6()
                return _Function(unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_01e70fa310, invoke, clone, state._function_code(unit_d2858cf93062.fn_packages_client_web_src_boot_client_ts_t_01e70fa310), (state, ))
            value_7 = value_6()
            value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_7, True)
        else:
            value_9 = local_t2p_l291_5809a249c8_0
            def value_10():
                def invoke(argument0):
                    return unit_888e6706d892.fn_packages_client_web_src_boot_client_ts_t_4e619acc7e(state, _Cell(argument0))
                def clone():
                    return value_10()
                return _Function(unit_888e6706d892.fn_packages_client_web_src_boot_client_ts_t_4e619acc7e, invoke, clone, state._function_code(unit_888e6706d892.fn_packages_client_web_src_boot_client_ts_t_4e619acc7e), (state, ))
            value_11 = value_10()
            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_9b8562d205 = False
def fn_packages_client_web_src_boot_client_ts_t_9b8562d205(state, local_t2p_l314_1c638b37ab_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_9b8562d205"
    if not _by_value:
        local_t2p_l314_1c638b37ab_0 = local_t2p_l314_1c638b37ab_0._value if not local_t2p_l314_1c638b37ab_0._state else local_t2p_l314_1c638b37ab_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_9b8562d205, unit_888e6706d892, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_9b8562d205:
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_b as unit_888e6706d892
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_client_ts_t_9b8562d205 = True
    try:
        value_2 = local_t2p_l314_1c638b37ab_0
        value_3 = local_t2p_l314_1c638b37ab_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "entry_4546", value_4, True)
        value_6 = local_t2p_l314_1c638b37ab_0
        def value_7():
            def invoke(argument0):
                return unit_888e6706d892.fn_packages_client_web_src_boot_client_ts_t_e879f88207(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_888e6706d892.fn_packages_client_web_src_boot_client_ts_t_e879f88207, invoke, clone, state._function_code(unit_888e6706d892.fn_packages_client_web_src_boot_client_ts_t_e879f88207), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_client_ts_t_b0c2a22c80 = False
def fn_packages_client_web_src_boot_client_ts_t_b0c2a22c80(state, local_t2p_l324_b4cf9a5979_0, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_client_ts_t_b0c2a22c80"
    if not _by_value:
        local_t2p_l324_b4cf9a5979_0 = local_t2p_l324_b4cf9a5979_0._value if not local_t2p_l324_b4cf9a5979_0._state else local_t2p_l324_b4cf9a5979_0.get()
    global _linked_fn_packages_client_web_src_boot_client_ts_t_b0c2a22c80, unit_a28d0c353178, unit_e5795a3a2abf
    if not _linked_fn_packages_client_web_src_boot_client_ts_t_b0c2a22c80:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_client_bc70d6baf0.functions import part_0 as unit_e5795a3a2abf
        _linked_fn_packages_client_web_src_boot_client_ts_t_b0c2a22c80 = True
    try:
        value_2 = local_t2p_l324_b4cf9a5979_0
        value_3 = local_t2p_l324_b4cf9a5979_0
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_2, "failures_4483", value_4, True)
        value_6 = local_t2p_l324_b4cf9a5979_0
        def value_7():
            def invoke(argument0):
                return unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_c768377f6c(state, _Cell(argument0))
            def clone():
                return value_7()
            return _Function(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_c768377f6c, invoke, clone, state._function_code(unit_e5795a3a2abf.fn_packages_client_web_src_boot_client_ts_t_c768377f6c), (state, ))
        value_8 = value_7()
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_8, True)
        return None
    except _Return as returned:
        return returned.value
