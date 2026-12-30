# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_ts_t2p_modu_5c2102435c = False
def fn_packages_client_web_src_boot_ts_t2p_modu_5c2102435c(state):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_modu_5c2102435c"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_modu_5c2102435c, unit_5f1acd6a945c, unit_d92e9b45c96d, unit_fd3dd3c1d566
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_modu_5c2102435c:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.web.src import boot_14a7c3d731 as unit_d92e9b45c96d
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_c as unit_fd3dd3c1d566
        _linked_fn_packages_client_web_src_boot_ts_t2p_modu_5c2102435c = True
    try:
        value_1 = state.global_packages_client_web_src_boot_ts_t2p_modu_3733135614
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_expo_1672d4f6b4(state)
            def clone():
                return value_2()
            return _Function(unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_expo_1672d4f6b4, invoke, clone, state._function_code(unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_expo_1672d4f6b4), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "AppWebEntry", value_1, "AppWebEntry_993", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = _Vector([value_5], 1)
        local_t2p_l6_67104717c4_6 = _Cell(value_6)
        value_8 = local_t2p_l6_67104717c4_6
        return value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f0d2318a24 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_f0d2318a24(state, local_t2p_l40_8779ef86a9_0, local_t2p_l41_2e65edf862_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_f0d2318a24"
    if not _by_value:
        local_t2p_l40_8779ef86a9_0 = local_t2p_l40_8779ef86a9_0._value if not local_t2p_l40_8779ef86a9_0._state else local_t2p_l40_8779ef86a9_0.get()
        local_t2p_l41_2e65edf862_1 = local_t2p_l41_2e65edf862_1._value if not local_t2p_l41_2e65edf862_1._state else local_t2p_l41_2e65edf862_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f0d2318a24, unit_02b11a81b8a3, unit_5f1acd6a945c, unit_978244ecfe9e, unit_9c5df2260528, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f0d2318a24:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_5 as unit_02b11a81b8a3
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.web.src import mount_5baeb50588 as unit_9c5df2260528
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f0d2318a24 = True
    try:
        value_3 = local_t2p_l41_2e65edf862_1
        value_4 = state.global_packages_client_web_src_mount_ts_t2p_mod_f5d82ddd96
        value_4 = value_4._value if not value_4._state else value_4.get()
        value_5 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_4, "mountClient", "mountClient", True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = local_t2p_l41_2e65edf862_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, "ctx_3980", True)
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l41_2e65edf862_1
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_10, True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "container", True)
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_9, value_13], 2)
        local_t2p_l42_cf6373f4d7_14 = _Cell(value_14)
        value_16 = local_t2p_l42_cf6373f4d7_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_17, "mountClient", True, True)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_18, True)
        value_20 = local_t2p_l41_2e65edf862_1
        value_21 = local_t2p_l40_8779ef86a9_0
        value_22 = _Cell(value_21)
        def value_23(capture0):
            def invoke(argument1):
                return unit_02b11a81b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_251d340663(state, capture0, _Cell(argument1))
            def clone():
                value_24 = capture0._value if not capture0._state else capture0.get()
                value_25 = _Cell(value_24)
                return value_23(value_25)
            return _Function(unit_02b11a81b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_251d340663, invoke, clone, state._function_code(unit_02b11a81b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_251d340663), (state, capture0,))
        value_26 = value_23(value_22)
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_26, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_00842cab9a = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_00842cab9a(state, local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_00842cab9a"
    if not _by_value:
        local_t2p_l111_90fcc95819_0 = local_t2p_l111_90fcc95819_0._value if not local_t2p_l111_90fcc95819_0._state else local_t2p_l111_90fcc95819_0.get()
        local_t2p_l112_d2555c70f0_1 = local_t2p_l112_d2555c70f0_1._value if not local_t2p_l112_d2555c70f0_1._state else local_t2p_l112_d2555c70f0_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_00842cab9a, unit_6dba4ea30aa8, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_00842cab9a:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_1 as unit_6dba4ea30aa8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_00842cab9a = True
    try:
        value_3 = local_t2p_l112_d2555c70f0_1
        value_4 = local_t2p_l112_d2555c70f0_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "modules_3508", value_5, True)
        value_7 = local_t2p_l112_d2555c70f0_1
        value_8 = local_t2p_l111_90fcc95819_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_6dba4ea30aa8.fn_packages_client_web_src_boot_ts_t2p_asyn_aeaac54de4(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_6dba4ea30aa8.fn_packages_client_web_src_boot_ts_t2p_asyn_aeaac54de4, invoke, clone, state._function_code(unit_6dba4ea30aa8.fn_packages_client_web_src_boot_ts_t2p_asyn_aeaac54de4), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_cbf99f52f1 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_cbf99f52f1(state, local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_cbf99f52f1"
    if not _by_value:
        local_t2p_l132_5f21fb8a24_1 = local_t2p_l132_5f21fb8a24_1._value if not local_t2p_l132_5f21fb8a24_1._state else local_t2p_l132_5f21fb8a24_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_cbf99f52f1, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_cbf99f52f1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_cbf99f52f1 = True
    try:
        value_3 = local_t2p_l132_5f21fb8a24_1
        value_4 = local_t2p_l132_5f21fb8a24_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_3, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f8048b86f7 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_f8048b86f7(state, local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_f8048b86f7"
    if not _by_value:
        local_t2p_l152_3241db987f_0 = local_t2p_l152_3241db987f_0._value if not local_t2p_l152_3241db987f_0._state else local_t2p_l152_3241db987f_0.get()
        local_t2p_l153_32630c5be0_1 = local_t2p_l153_32630c5be0_1._value if not local_t2p_l153_32630c5be0_1._state else local_t2p_l153_32630c5be0_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f8048b86f7, unit_69b94ece6019, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f8048b86f7:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_3 as unit_69b94ece6019
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f8048b86f7 = True
    try:
        value_3 = local_t2p_l153_32630c5be0_1
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "globalThis", True, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "__DSH_BOOT_READY__", True)
        local_t2p_l154_d6377fcd0c_5 = value_5
        value_7 = local_t2p_l154_d6377fcd0c_5
        value_8 = value_7.tag
        value_9 = value_8 == 0
        value_10 = value_9
        if not value_9:
            value_11 = local_t2p_l154_d6377fcd0c_5
            value_12 = value_11.tag
            value_13 = value_12 == 1
            value_10 = value_13
        if value_10:
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_14 = value_15
        else:
            value_16 = local_t2p_l154_d6377fcd0c_5
            value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "promise", True)
            value_14 = value_17
        value_18 = value_14
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_18, True)
        value_20 = local_t2p_l153_32630c5be0_1
        value_21 = local_t2p_l152_3241db987f_0
        value_22 = _Cell(value_21)
        def value_23(capture0):
            def invoke(argument1):
                return unit_69b94ece6019.fn_packages_client_web_src_boot_ts_t2p_asyn_f4bd85b40a(state, capture0, _Cell(argument1))
            def clone():
                value_24 = capture0._value if not capture0._state else capture0.get()
                value_25 = _Cell(value_24)
                return value_23(value_25)
            return _Function(unit_69b94ece6019.fn_packages_client_web_src_boot_ts_t2p_asyn_f4bd85b40a, invoke, clone, state._function_code(unit_69b94ece6019.fn_packages_client_web_src_boot_ts_t2p_asyn_f4bd85b40a), (state, capture0,))
        value_26 = value_23(value_22)
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_26, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_59fb60ba9f = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_59fb60ba9f(state, local_t2p_l157_50fb04dc1b_0, local_t2p_l158_d72a5b5a82_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_59fb60ba9f"
    if not _by_value:
        local_t2p_l157_50fb04dc1b_0 = local_t2p_l157_50fb04dc1b_0._value if not local_t2p_l157_50fb04dc1b_0._state else local_t2p_l157_50fb04dc1b_0.get()
        local_t2p_l158_d72a5b5a82_1 = local_t2p_l158_d72a5b5a82_1._value if not local_t2p_l158_d72a5b5a82_1._state else local_t2p_l158_d72a5b5a82_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_59fb60ba9f, unit_a28d0c353178, unit_f1f35b87b8a3, unit_f5c43983ab44
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_59fb60ba9f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_b as unit_f1f35b87b8a3
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_d as unit_f5c43983ab44
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_59fb60ba9f = True
    try:
        value_3 = local_t2p_l158_d72a5b5a82_1
        value_4 = local_t2p_l157_50fb04dc1b_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_37b382ab36(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_37b382ab36, invoke, clone, state._function_code(unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_37b382ab36), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e(state, value_3, value_9, True)
        value_11 = local_t2p_l158_d72a5b5a82_1
        value_12 = local_t2p_l157_50fb04dc1b_0
        value_13 = _Cell(value_12)
        def value_14(capture0):
            def invoke(argument1):
                return unit_f5c43983ab44.fn_packages_client_web_src_boot_ts_t2p_asyn_8c50a93710(state, capture0, _Cell(argument1))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _Cell(value_15)
                return value_14(value_16)
            return _Function(unit_f5c43983ab44.fn_packages_client_web_src_boot_ts_t2p_asyn_8c50a93710, invoke, clone, state._function_code(unit_f5c43983ab44.fn_packages_client_web_src_boot_ts_t2p_asyn_8c50a93710), (state, capture0,))
        value_17 = value_14(value_13)
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_17, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_658bd03d1c = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_658bd03d1c(state, local_t2p_l304_f7bf752b09_0, local_t2p_l305_b60955803d_1, _by_value=False) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_658bd03d1c"
    if not _by_value:
        local_t2p_l304_f7bf752b09_0 = local_t2p_l304_f7bf752b09_0._value if not local_t2p_l304_f7bf752b09_0._state else local_t2p_l304_f7bf752b09_0.get()
        local_t2p_l305_b60955803d_1 = local_t2p_l305_b60955803d_1._value if not local_t2p_l305_b60955803d_1._state else local_t2p_l305_b60955803d_1.get()
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_658bd03d1c, unit_a28d0c353178, unit_fd3dd3c1d566
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_658bd03d1c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_c as unit_fd3dd3c1d566
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_658bd03d1c = True
    try:
        value_3 = local_t2p_l305_b60955803d_1
        value_4 = local_t2p_l304_f7bf752b09_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_asyn_5c3a7f884c(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_asyn_5c3a7f884c, invoke, clone, state._function_code(unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_asyn_5c3a7f884c), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value
