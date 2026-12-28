# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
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
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("AppWebEntry")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global_packages_client_web_src_boot_ts_t2p_modu_3733135614.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("AppWebEntry_993")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_expo_1672d4f6b4(state)
                    def clone():
                        return value_5()
                    return _Function(unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_expo_1672d4f6b4, invoke, clone, state._function_code(unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_expo_1672d4f6b4), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l6_67104717c4_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_12 = local_t2p_l6_67104717c4_10
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f0d2318a24 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_f0d2318a24(state, local_t2p_l40_8779ef86a9_0, local_t2p_l41_2e65edf862_1) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_f0d2318a24"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f0d2318a24, unit_02b11a81b8a3, unit_5f1acd6a945c, unit_9c5df2260528, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f0d2318a24:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_5 as unit_02b11a81b8a3
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.web.src import mount_5baeb50588 as unit_9c5df2260528
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f0d2318a24 = True
    with state._heap.frame(state, (local_t2p_l40_8779ef86a9_0, local_t2p_l41_2e65edf862_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l41_2e65edf862_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = state.global_packages_client_web_src_mount_ts_t2p_mod_f5d82ddd96.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("mountClient")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("mountClient")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_6, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l41_2e65edf862_1.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("ctx_3980")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_14, value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l41_2e65edf862_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("container")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _roots.keep(_Vector([value_17, value_24], 2))
                        local_t2p_l42_cf6373f4d7_25 = _roots.bind(_Cell(value_25))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l42_cf6373f4d7_25)
                    value_28 = value_27
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("mountClient")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCallSource_90195____fc89731b6c(state, value_10, value_12, value_29, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l41_2e65edf862_1.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l40_8779ef86a9_0.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                def value_39(capture0):
                    def invoke(argument1):
                        return unit_02b11a81b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_251d340663(state, capture0, _Cell(argument1))
                    def clone():
                        value_40 = capture0.get()
                        value_41 = _Cell(value_40)
                        return value_39(value_41)
                    return _Function(unit_02b11a81b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_251d340663, invoke, clone, state._function_code(unit_02b11a81b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_251d340663), (state, capture0,))
                value_42 = _roots.keep(value_39(value_38))
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_36, value_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_00842cab9a = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_00842cab9a(state, local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_00842cab9a"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_00842cab9a, unit_6dba4ea30aa8, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_00842cab9a:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_1 as unit_6dba4ea30aa8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_00842cab9a = True
    with state._heap.frame(state, (local_t2p_l111_90fcc95819_0, local_t2p_l112_d2555c70f0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l112_d2555c70f0_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("modules_3508")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l112_d2555c70f0_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, value_5, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l112_d2555c70f0_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l111_90fcc95819_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_6dba4ea30aa8.fn_packages_client_web_src_boot_ts_t2p_asyn_aeaac54de4(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_6dba4ea30aa8.fn_packages_client_web_src_boot_ts_t2p_asyn_aeaac54de4, invoke, clone, state._function_code(unit_6dba4ea30aa8.fn_packages_client_web_src_boot_ts_t2p_asyn_aeaac54de4), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_cbf99f52f1 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_cbf99f52f1(state, local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_cbf99f52f1"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_cbf99f52f1, unit_a28d0c353178
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_cbf99f52f1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_cbf99f52f1 = True
    with state._heap.frame(state, (local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l132_5f21fb8a24_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l132_5f21fb8a24_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_4, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f8048b86f7 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_f8048b86f7(state, local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_f8048b86f7"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f8048b86f7, unit_69b94ece6019, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f8048b86f7:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_3 as unit_69b94ece6019
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_f8048b86f7 = True
    with state._heap.frame(state, (local_t2p_l152_3241db987f_0, local_t2p_l153_32630c5be0_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l153_32630c5be0_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("globalThis")
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(True)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("__DSH_BOOT_READY__")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l154_d6377fcd0c_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l154_d6377fcd0c_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = local_t2p_l154_d6377fcd0c_10
                    value_13 = value_12.tag
                    value_14 = value_13 == 0
                    value_15 = value_14
                    if not value_14:
                        value_16 = local_t2p_l154_d6377fcd0c_10
                        value_17 = value_16.tag
                        value_18 = value_17 == 1
                        value_15 = value_18
                    if value_15:
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_20)
                        value_19 = value_20
                    else:
                        value_21 = local_t2p_l154_d6377fcd0c_10
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("promise")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_19 = value_24
                    value_25 = _roots.keep(value_19)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l153_32630c5be0_1.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l152_3241db987f_0.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                def value_32(capture0):
                    def invoke(argument1):
                        return unit_69b94ece6019.fn_packages_client_web_src_boot_ts_t2p_asyn_f4bd85b40a(state, capture0, _Cell(argument1))
                    def clone():
                        value_33 = capture0.get()
                        value_34 = _Cell(value_33)
                        return value_32(value_34)
                    return _Function(unit_69b94ece6019.fn_packages_client_web_src_boot_ts_t2p_asyn_f4bd85b40a, invoke, clone, state._function_code(unit_69b94ece6019.fn_packages_client_web_src_boot_ts_t2p_asyn_f4bd85b40a), (state, capture0,))
                value_35 = _roots.keep(value_32(value_31))
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_59fb60ba9f = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_59fb60ba9f(state, local_t2p_l157_50fb04dc1b_0, local_t2p_l158_d72a5b5a82_1) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_59fb60ba9f"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_59fb60ba9f, unit_a28d0c353178, unit_f1f35b87b8a3, unit_f5c43983ab44
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_59fb60ba9f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_b as unit_f1f35b87b8a3
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_d as unit_f5c43983ab44
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_59fb60ba9f = True
    with state._heap.frame(state, (local_t2p_l157_50fb04dc1b_0, local_t2p_l158_d72a5b5a82_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l158_d72a5b5a82_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l157_50fb04dc1b_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_37b382ab36(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_37b382ab36, invoke, clone, state._function_code(unit_f1f35b87b8a3.fn_packages_client_web_src_boot_ts_t2p_asyn_37b382ab36), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_20221___53d7919f0e(state, value_4, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l158_d72a5b5a82_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l157_50fb04dc1b_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17(capture0):
                    def invoke(argument1):
                        return unit_f5c43983ab44.fn_packages_client_web_src_boot_ts_t2p_asyn_8c50a93710(state, capture0, _Cell(argument1))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        return value_17(value_19)
                    return _Function(unit_f5c43983ab44.fn_packages_client_web_src_boot_ts_t2p_asyn_8c50a93710, invoke, clone, state._function_code(unit_f5c43983ab44.fn_packages_client_web_src_boot_ts_t2p_asyn_8c50a93710), (state, capture0,))
                value_20 = _roots.keep(value_17(value_16))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_658bd03d1c = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_658bd03d1c(state, local_t2p_l304_f7bf752b09_0, local_t2p_l305_b60955803d_1) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_658bd03d1c"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_658bd03d1c, unit_a28d0c353178, unit_fd3dd3c1d566
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_658bd03d1c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_c as unit_fd3dd3c1d566
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_658bd03d1c = True
    with state._heap.frame(state, (local_t2p_l304_f7bf752b09_0, local_t2p_l305_b60955803d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l305_b60955803d_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l304_f7bf752b09_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_asyn_5c3a7f884c(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_asyn_5c3a7f884c, invoke, clone, state._function_code(unit_fd3dd3c1d566.fn_packages_client_web_src_boot_ts_t2p_asyn_5c3a7f884c), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
