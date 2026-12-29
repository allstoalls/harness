# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1717_36a4f19f9c = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1717_36a4f19f9c(state, local_t2p_l558_a50ee4c0e6_0, local_t2p_l559_2c535902bc_1, local_t2p_l560_5d6fc149fa_2, local_t2p_l561_b018810c9d_3, local_t2p_l562_5ff29ab6b7_4, local_t2p_l563_4270d02cdb_5, local_t2p_l564_efa1141083_6):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1717_36a4f19f9c"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1717_36a4f19f9c, unit_4d89f1d7a209, unit_5af20307eeeb
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1717_36a4f19f9c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1717_36a4f19f9c = True
    with state._heap.frame(state, (local_t2p_l558_a50ee4c0e6_0, local_t2p_l559_2c535902bc_1, local_t2p_l560_5d6fc149fa_2, local_t2p_l561_b018810c9d_3, local_t2p_l562_5ff29ab6b7_4, local_t2p_l563_4270d02cdb_5, local_t2p_l564_efa1141083_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l558_a50ee4c0e6_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l559_2c535902bc_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l560_5d6fc149fa_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l564_efa1141083_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l561_b018810c9d_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l562_5ff29ab6b7_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l564_efa1141083_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l564_efa1141083_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(1.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_fn_17174__f618b35422(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24, value_29)
                _stmt_stack[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_174_75265a13c3 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_174_75265a13c3(state, local_t2p_l601_17bd24895f_0, local_t2p_l602_35ad8f350d_1, local_t2p_l603_659002e41b_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_174_75265a13c3"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_174_75265a13c3, unit_a28d0c353178, unit_dcd72f028c34
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_174_75265a13c3:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_174_75265a13c3 = True
    with state._heap.frame(state, (local_t2p_l601_17bd24895f_0, local_t2p_l602_35ad8f350d_1, local_t2p_l603_659002e41b_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l603_659002e41b_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l603_659002e41b_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("reason_17438")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_10)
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
                value_12 = local_t2p_l603_659002e41b_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l601_17bd24895f_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l602_35ad8f350d_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_174_73501a1e54(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_174_73501a1e54, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_174_73501a1e54), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_24)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_174_f3354fb1ea = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_174_f3354fb1ea(state, local_t2p_l614_a15f3c9119_0, local_t2p_l615_35d3ad9da5_1, local_t2p_l616_95e6760c10_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_174_f3354fb1ea"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_174_f3354fb1ea, unit_065c0f55de4e, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_174_f3354fb1ea:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_174_f3354fb1ea = True
    with state._heap.frame(state, (local_t2p_l614_a15f3c9119_0, local_t2p_l615_35d3ad9da5_1, local_t2p_l616_95e6760c10_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l616_95e6760c10_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("reason_17438")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l616_95e6760c10_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, value_6, value_10)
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
                value_12 = local_t2p_l616_95e6760c10_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l614_a15f3c9119_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l615_35d3ad9da5_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_174_80cc11853e(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_174_80cc11853e, invoke, clone, state._function_code(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_174_80cc11853e), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_24)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_20_f9bfb98833 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_20_f9bfb98833(state, local_t2p_l991_c63456b38a_0, local_t2p_l992_84ffb169fd_1):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_20_f9bfb98833"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_20_f9bfb98833, unit_514c3ba0a3be, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_20_f9bfb98833:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_20_f9bfb98833 = True
    with state._heap.frame(state, (local_t2p_l991_c63456b38a_0, local_t2p_l992_84ffb169fd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_3 = _Vector([], 0)
                                        local_t2p_l993_41c02d6681_3 = _roots.bind(_Cell(value_3))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_5 = _roots.keep(local_t2p_l993_41c02d6681_3)
                                        value_6 = _Cell(value_5)
                                        _stmt_stack[-1].append(value_6)
                                        value_7 = local_t2p_l992_84ffb169fd_1.get()
                                        _stmt_stack[-1].append(value_7)
                                        value_8 = _Cell(value_7)
                                        _stmt_stack[-1].append(value_8)
                                        value_9 = _Cell("_disposables")
                                        _stmt_stack[-1].append(value_9)
                                        value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_8, value_9)
                                        _stmt_stack[-1].append(value_10)
                                        value_11 = _Cell(value_10)
                                        _stmt_stack[-1].append(value_11)
                                        value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsSpreadInto_287229____f4274b8655(state, value_6, value_11)
                                    value_13 = _roots.keep(local_t2p_l993_41c02d6681_3)
                                    value_14 = value_13
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsArrayNew_63963____38fa4c4abc(state, value_15)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l994_e408dcbc06_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l994_e408dcbc06_16)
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
                                value_18 = local_t2p_l994_e408dcbc06_16
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = "map"
                                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_19, value_22)
                                _stmt_stack[-1].append(value_23)
                                local_t2p_l995_e0740b51c7_23 = value_23
                                _roots.scopes[-1].append(local_t2p_l995_e0740b51c7_23)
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
                                value_25 = local_t2p_l994_e408dcbc06_16
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l995_e0740b51c7_23
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_26, value_28)
                                _stmt_stack[-1].append(value_29)
                                local_t2p_l996_fe74c5e2ac_29 = value_29
                                _roots.scopes[-1].append(local_t2p_l996_fe74c5e2ac_29)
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
                            value_31 = local_t2p_l996_fe74c5e2ac_29
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l994_e408dcbc06_16
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l995_e0740b51c7_23
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_37 = _Cell("")
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell("")
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(False)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(True)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l991_c63456b38a_0.get()
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    def value_44(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_2034_44206c4bc4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_45 = capture0.get()
                                            value_46 = _Cell(value_45)
                                            return value_44(value_46)
                                        return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_2034_44206c4bc4, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_2034_44206c4bc4), (state, capture0,))
                                    value_47 = _roots.keep(value_44(value_43))
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_37, value_38, value_39, value_40, value_41, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _roots.keep(_Vector([value_50], 1))
                                    local_t2p_l997_2b492acdb8_51 = _roots.bind(_Cell(value_51))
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
                                value_53 = _roots.keep(local_t2p_l997_2b492acdb8_51)
                                value_54 = value_53
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_32, value_34, value_36, value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = value_56
                        local_t2p_l998_cf72a4614e_57 = value_57
                        _roots.scopes[-1].append(local_t2p_l998_cf72a4614e_57)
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
                        value_59 = local_t2p_l998_cf72a4614e_57
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = "filter"
                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_60, value_63)
                        _stmt_stack[-1].append(value_64)
                        local_t2p_l999_3cd42adecc_64 = value_64
                        _roots.scopes[-1].append(local_t2p_l999_3cd42adecc_64)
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
                        value_66 = local_t2p_l998_cf72a4614e_57
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = local_t2p_l999_3cd42adecc_64
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_67, value_69)
                        _stmt_stack[-1].append(value_70)
                        local_t2p_l1000_690feb8b54_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l1000_690feb8b54_70)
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
                    value_72 = local_t2p_l1000_690feb8b54_70
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = local_t2p_l998_cf72a4614e_57
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = local_t2p_l999_3cd42adecc_64
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_78 = _Cell("Boolean")
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(True)
                            _stmt_stack[-1].append(value_79)
                            value_80 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_78, value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _roots.keep(_Vector([value_81], 1))
                            local_t2p_l1001_6a48753693_82 = _roots.bind(_Cell(value_82))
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
                        value_84 = _roots.keep(local_t2p_l1001_6a48753693_82)
                        value_85 = value_84
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_73, value_75, value_77, value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = value_87
                _roots.operands[0].append(value_88)
                return value_88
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
                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_89)
                return value_89
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_vendor_cordis_src_fiber_ts_t2p_call_2027_83e4fcb92b(state, local_t2p_l1002_a29de88e82_0, local_t2p_l1003_db9667e87b_1, local_t2p_l1004_c427ada3bf_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2027_83e4fcb92b"
    with state._heap.frame(state, (local_t2p_l1002_a29de88e82_0, local_t2p_l1003_db9667e87b_1, local_t2p_l1004_c427ada3bf_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1002_a29de88e82_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1003_db9667e87b_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = fn_vendor_cordis_src_fiber_ts_t2p_method_20_f9bfb98833(state, value_5, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_20_9d94eb2053 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_20_9d94eb2053(state, local_t2p_l1010_9d06159309_0, local_t2p_l1011_0b8148a55f_1, local_t2p_l1012_d9641f60b9_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_20_9d94eb2053"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_20_9d94eb2053, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_20_9d94eb2053:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_20_9d94eb2053 = True
    with state._heap.frame(state, (local_t2p_l1010_9d06159309_0, local_t2p_l1011_0b8148a55f_1, local_t2p_l1012_d9641f60b9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("oldState")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1013_78f7c393d1_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1013_78f7c393d1_6)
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
                value_8 = local_t2p_l1013_78f7c393d1_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1011_0b8148a55f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("state")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_14)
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
                with _roots.heap.scope_context:
                    try:
                        value_16 = local_t2p_l1011_0b8148a55f_1.get()
                        local_t2p_l1014_c613cca9a6_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l1014_c613cca9a6_16)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_18 = "state"
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                        local_t2p_l1015_0e45ce844a_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l1015_0e45ce844a_19)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_21 = local_t2p_l1012_d9641f60b9_2.get()
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell(value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_25 = _Vector([], 0)
                                            local_t2p_l1016_c31e294762_25 = _roots.bind(_Cell(value_25))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_27 = _roots.keep(local_t2p_l1016_c31e294762_25)
                                        value_28 = value_27
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell("callback")
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(True)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_22, value_24, value_29, value_30, value_31)
                                    _stmt_stack[-1].append(value_32)
                                    local_t2p_l1017_9476119c8e_32 = value_32
                                    _roots.scopes[-1].append(local_t2p_l1017_9476119c8e_32)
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
                                value_34 = local_t2p_l1017_9476119c8e_32
                                value_35 = value_34.tag
                                value_36 = value_35 == 0
                                value_37 = value_36
                                if not value_36:
                                    value_38 = local_t2p_l1017_9476119c8e_32
                                    value_39 = value_38.tag
                                    value_40 = value_39 == 1
                                    value_37 = value_40
                                if value_37:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_42 = local_t2p_l1011_0b8148a55f_1.get()
                                            local_t2p_l1018_14cb2ba68c_42 = value_42
                                            _roots.scopes[-1].append(local_t2p_l1018_14cb2ba68c_42)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_44 = local_t2p_l1018_14cb2ba68c_42
                                            value_45 = _Cell(value_44)
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = "_getState"
                                            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = _Cell(value_47)
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_45, value_48)
                                            _stmt_stack[-1].append(value_49)
                                            local_t2p_l1019_ac9ed1027f_49 = value_49
                                            _roots.scopes[-1].append(local_t2p_l1019_ac9ed1027f_49)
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
                                            value_51 = local_t2p_l1018_14cb2ba68c_42
                                            value_52 = _Cell(value_51)
                                            _stmt_stack[-1].append(value_52)
                                            value_53 = local_t2p_l1019_ac9ed1027f_49
                                            value_54 = _Cell(value_53)
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_52, value_54)
                                            _stmt_stack[-1].append(value_55)
                                            local_t2p_l1020_1030a3f7bd_55 = value_55
                                            _roots.scopes[-1].append(local_t2p_l1020_1030a3f7bd_55)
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
                                        value_57 = local_t2p_l1020_1030a3f7bd_55
                                        value_58 = _Cell(value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = local_t2p_l1018_14cb2ba68c_42
                                        value_60 = _Cell(value_59)
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = local_t2p_l1019_ac9ed1027f_49
                                        value_62 = _Cell(value_61)
                                        _stmt_stack[-1].append(value_62)
                                        def value_63():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_64 = _Vector([], 0)
                                                    local_t2p_l1021_4bcb4f8976_64 = _roots.bind(_Cell(value_64))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_66 = _roots.keep(local_t2p_l1021_4bcb4f8976_64)
                                                value_67 = value_66
                                            return value_67
                                        value_68 = _roots.keep(value_63())
                                        value_69 = _Cell(value_68)
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_58, value_60, value_62, value_69)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = value_70
                                    value_41 = value_71
                                else:
                                    value_72 = local_t2p_l1017_9476119c8e_32
                                    value_41 = value_72
                                value_73 = _roots.keep(value_41)
                            local_t2p_l1022_a0269abee9_73 = value_73
                            _roots.scopes[-1].append(local_t2p_l1022_a0269abee9_73)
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
                            value_75 = local_t2p_l1014_c613cca9a6_16
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = local_t2p_l1015_0e45ce844a_19
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = local_t2p_l1022_a0269abee9_73
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(True)
                            _stmt_stack[-1].append(value_81)
                            value_82 = unit_de618a50001c.fn_t2p_rt_core_ts_jsSetKeyMode_348268____62982283cd(state, value_76, value_78, value_80, value_81)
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
                        value_83 = local_t2p_l1022_a0269abee9_73
                        value_84 = value_83
                    value_85 = _roots.keep(value_84)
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
                value_86 = local_t2p_l1013_78f7c393d1_6
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l1011_0b8148a55f_1.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell("state")
                _stmt_stack[-1].append(value_92)
                value_93 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_91, value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_89, value_94)
                value_96 = value_95
                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_96,))
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_98)
                if value_99:
                    _stmt_stack.append([])
                    try:
                        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_100)
                        raise _Return(value_100)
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
                else:
                    pass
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_101 = local_t2p_l1011_0b8148a55f_1.get()
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell("context")
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_102, value_103)
                        _stmt_stack[-1].append(value_104)
                        local_t2p_l1023_c295018892_104 = value_104
                        _roots.scopes[-1].append(local_t2p_l1023_c295018892_104)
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
                        value_106 = local_t2p_l1023_c295018892_104
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = "emit"
                        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_108,))
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_107, value_110)
                        _stmt_stack[-1].append(value_111)
                        local_t2p_l1024_b77f686448_111 = value_111
                        _roots.scopes[-1].append(local_t2p_l1024_b77f686448_111)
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
                        value_113 = local_t2p_l1023_c295018892_104
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = local_t2p_l1024_b77f686448_111
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_114, value_116)
                        _stmt_stack[-1].append(value_117)
                        local_t2p_l1025_d9659c70bd_117 = value_117
                        _roots.scopes[-1].append(local_t2p_l1025_d9659c70bd_117)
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
                    value_119 = local_t2p_l1025_d9659c70bd_117
                    value_120 = _Cell(value_119)
                    _stmt_stack[-1].append(value_120)
                    value_121 = local_t2p_l1023_c295018892_104
                    value_122 = _Cell(value_121)
                    _stmt_stack[-1].append(value_122)
                    value_123 = local_t2p_l1024_b77f686448_111
                    value_124 = _Cell(value_123)
                    _stmt_stack[-1].append(value_124)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_125 = "internal/status"
                            value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_125,))
                            _stmt_stack[-1].append(value_126)
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = local_t2p_l1011_0b8148a55f_1.get()
                            _stmt_stack[-1].append(value_128)
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = local_t2p_l1013_78f7c393d1_6
                            value_131 = _Cell(value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = _roots.keep(_Vector([value_127, value_129, value_133], 3))
                            local_t2p_l1026_e9986fd524_134 = _roots.bind(_Cell(value_134))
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
                        value_136 = _roots.keep(local_t2p_l1026_e9986fd524_134)
                        value_137 = value_136
                    value_138 = _Cell(value_137)
                    _stmt_stack[-1].append(value_138)
                    value_139 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_120, value_122, value_124, value_138)
                    _stmt_stack[-1].append(value_139)
                    value_140 = value_139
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_141 = local_t2p_l1013_78f7c393d1_6
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = 2.0
                        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_145,))
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_144, value_147)
                        value_149 = not (value_148)
                        value_150 = value_149
                        value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_150,))
                        _stmt_stack[-1].append(value_151)
                        local_t2p_l1027_13f322c0dc_151 = value_151
                        _roots.scopes[-1].append(local_t2p_l1027_13f322c0dc_151)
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
                    value_153 = local_t2p_l1027_13f322c0dc_151
                    value_154 = _Cell(value_153)
                    _stmt_stack[-1].append(value_154)
                    value_155 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_154)
                    if value_155:
                        value_157 = local_t2p_l1011_0b8148a55f_1.get()
                        _stmt_stack[-1].append(value_157)
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell("state")
                        _stmt_stack[-1].append(value_159)
                        value_160 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_158, value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = 2.0
                        value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_162,))
                        _stmt_stack[-1].append(value_163)
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_161, value_164)
                        value_166 = not (value_165)
                        value_167 = value_166
                        value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_167,))
                        _stmt_stack[-1].append(value_168)
                        value_156 = value_168
                    else:
                        value_169 = local_t2p_l1027_13f322c0dc_151
                        value_156 = value_169
                    value_170 = _roots.keep(value_156)
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_171)
                if value_172:
                    _stmt_stack.append([])
                    try:
                        value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_173)
                        raise _Return(value_173)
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
                else:
                    pass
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_174 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_174)
                                value_175 = _Cell(True)
                                _stmt_stack[-1].append(value_175)
                                value_176 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_174, value_175)
                                _stmt_stack[-1].append(value_176)
                                local_t2p_l1028_479a90378c_176 = value_176
                                _roots.scopes[-1].append(local_t2p_l1028_479a90378c_176)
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
                                value_178 = local_t2p_l1028_479a90378c_176
                                value_179 = _Cell(value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = "ownKeys"
                                value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_180,))
                                _stmt_stack[-1].append(value_181)
                                value_182 = _Cell(value_181)
                                _stmt_stack[-1].append(value_182)
                                value_183 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_179, value_182)
                                _stmt_stack[-1].append(value_183)
                                local_t2p_l1029_2426763fb3_183 = value_183
                                _roots.scopes[-1].append(local_t2p_l1029_2426763fb3_183)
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
                                value_185 = local_t2p_l1028_479a90378c_176
                                value_186 = _Cell(value_185)
                                _stmt_stack[-1].append(value_186)
                                value_187 = local_t2p_l1029_2426763fb3_183
                                value_188 = _Cell(value_187)
                                _stmt_stack[-1].append(value_188)
                                value_189 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_186, value_188)
                                _stmt_stack[-1].append(value_189)
                                local_t2p_l1030_27ce635381_189 = value_189
                                _roots.scopes[-1].append(local_t2p_l1030_27ce635381_189)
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
                            value_191 = local_t2p_l1030_27ce635381_189
                            value_192 = _Cell(value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = local_t2p_l1028_479a90378c_176
                            value_194 = _Cell(value_193)
                            _stmt_stack[-1].append(value_194)
                            value_195 = local_t2p_l1029_2426763fb3_183
                            value_196 = _Cell(value_195)
                            _stmt_stack[-1].append(value_196)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_197 = local_t2p_l1011_0b8148a55f_1.get()
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = _Cell(value_197)
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = _Cell("ctx")
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_198, value_199)
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = _Cell(value_200)
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = _Cell("reflect")
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_201, value_202)
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = _Cell(value_203)
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = _Cell("store")
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_204, value_205)
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = _Cell(value_206)
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = _roots.keep(_Vector([value_207], 1))
                                    local_t2p_l1031_6529ea265b_208 = _roots.bind(_Cell(value_208))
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
                                value_210 = _roots.keep(local_t2p_l1031_6529ea265b_208)
                                value_211 = value_210
                            value_212 = _Cell(value_211)
                            _stmt_stack[-1].append(value_212)
                            value_213 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_192, value_194, value_196, value_212)
                            _stmt_stack[-1].append(value_213)
                            value_214 = value_213
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsForOfStart_281304____ff684afb2c(state, value_215)
                        _stmt_stack[-1].append(value_216)
                        local_t2p_l1032_ef2c76b35d_216 = _roots.bind(_Cell(value_216))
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
                        value_218 = local_t2p_l1032_ef2c76b35d_216.get()
                        _stmt_stack[-1].append(value_218)
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = _Cell(0.0)
                        _stmt_stack[-1].append(value_220)
                        value_221 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfNext_284618____f72e68ef71(state, value_219, value_220)
                        local_t2p_l1033_2226c52d3e_221 = value_221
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
                    with _roots.heap.statement_context:
                        value_223 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_225 = local_t2p_l1033_2226c52d3e_221
                                            value_226 = value_225 >= 0.0
                                            value_227 = value_226
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_227:
                                            break
                                        try:
                                            def value_228():
                                                nonlocal local_t2p_l1033_2226c52d3e_221
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_229 = local_t2p_l1032_ef2c76b35d_216.get()
                                                        _stmt_stack[-1].append(value_229)
                                                        value_230 = _Cell(value_229)
                                                        _stmt_stack[-1].append(value_230)
                                                        value_231 = local_t2p_l1033_2226c52d3e_221
                                                        value_232 = _Cell(value_231)
                                                        _stmt_stack[-1].append(value_232)
                                                        value_233 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsForOfAt_286145____ed41813dc3(state, value_230, value_232)
                                                        _stmt_stack[-1].append(value_233)
                                                        local_t2p_l1034_89709077ed_233 = value_233
                                                        _roots.scopes[-1].append(local_t2p_l1034_89709077ed_233)
                                                    with _roots.heap.statement_context:
                                                        value_235 = _Cell("impl")
                                                        _stmt_stack[-1].append(value_235)
                                                        value_236 = _Cell(False)
                                                        _stmt_stack[-1].append(value_236)
                                                        value_237 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_235, value_236)
                                                        _stmt_stack[-1].append(value_237)
                                                        local_t2p_l1035_96afe2a29e_237 = value_237
                                                        _roots.scopes[-1].append(local_t2p_l1035_96afe2a29e_237)
                                                    with _roots.heap.statement_context:
                                                        value_239 = local_t2p_l1035_96afe2a29e_237
                                                        value_240 = _Cell(value_239)
                                                        _stmt_stack[-1].append(value_240)
                                                        value_241 = local_t2p_l1011_0b8148a55f_1.get()
                                                        _stmt_stack[-1].append(value_241)
                                                        value_242 = _Cell(value_241)
                                                        _stmt_stack[-1].append(value_242)
                                                        value_243 = _Cell("ctx")
                                                        _stmt_stack[-1].append(value_243)
                                                        value_244 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_242, value_243)
                                                        _stmt_stack[-1].append(value_244)
                                                        value_245 = _Cell(value_244)
                                                        _stmt_stack[-1].append(value_245)
                                                        value_246 = _Cell("reflect")
                                                        _stmt_stack[-1].append(value_246)
                                                        value_247 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_245, value_246)
                                                        _stmt_stack[-1].append(value_247)
                                                        value_248 = _Cell(value_247)
                                                        _stmt_stack[-1].append(value_248)
                                                        value_249 = _Cell("store")
                                                        _stmt_stack[-1].append(value_249)
                                                        value_250 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_248, value_249)
                                                        _stmt_stack[-1].append(value_250)
                                                        value_251 = _Cell(value_250)
                                                        _stmt_stack[-1].append(value_251)
                                                        value_252 = local_t2p_l1034_89709077ed_233
                                                        value_253 = _Cell(value_252)
                                                        _stmt_stack[-1].append(value_253)
                                                        value_254 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGetKey_352536____6b528d1819(state, value_251, value_253)
                                                        _stmt_stack[-1].append(value_254)
                                                        value_255 = _Cell(value_254)
                                                        _stmt_stack[-1].append(value_255)
                                                        value_256 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_240, value_255)
                                                    with _roots.heap.statement_context:
                                                        value_257 = local_t2p_l1035_96afe2a29e_237
                                                        value_258 = _Cell(value_257)
                                                        _stmt_stack[-1].append(value_258)
                                                        value_259 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_258)
                                                        _stmt_stack[-1].append(value_259)
                                                        value_260 = _Cell(value_259)
                                                        _stmt_stack[-1].append(value_260)
                                                        value_261 = _Cell("ctx")
                                                        _stmt_stack[-1].append(value_261)
                                                        value_262 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_260, value_261)
                                                        _stmt_stack[-1].append(value_262)
                                                        value_263 = _Cell(value_262)
                                                        _stmt_stack[-1].append(value_263)
                                                        value_264 = _Cell("fiber")
                                                        _stmt_stack[-1].append(value_264)
                                                        value_265 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_263, value_264)
                                                        _stmt_stack[-1].append(value_265)
                                                        value_266 = _Cell(value_265)
                                                        _stmt_stack[-1].append(value_266)
                                                        value_267 = local_t2p_l1011_0b8148a55f_1.get()
                                                        _stmt_stack[-1].append(value_267)
                                                        value_268 = _Cell(value_267)
                                                        _stmt_stack[-1].append(value_268)
                                                        value_269 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsStrictEqual_116566____0f31831115(state, value_266, value_268)
                                                        value_270 = not (value_269)
                                                        value_271 = value_270
                                                        value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_271,))
                                                        _stmt_stack[-1].append(value_272)
                                                        value_273 = _Cell(value_272)
                                                        _stmt_stack[-1].append(value_273)
                                                        value_274 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_133328____bd14c9e5fd(state, value_273)
                                                        if value_274:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_275 = local_t2p_l1011_0b8148a55f_1.get()
                                                                        _stmt_stack[-1].append(value_275)
                                                                        value_276 = _Cell(value_275)
                                                                        _stmt_stack[-1].append(value_276)
                                                                        value_277 = _Cell("ctx")
                                                                        _stmt_stack[-1].append(value_277)
                                                                        value_278 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_276, value_277)
                                                                        _stmt_stack[-1].append(value_278)
                                                                        local_t2p_l1036_fc230e2556_278 = value_278
                                                                        _roots.scopes[-1].append(local_t2p_l1036_fc230e2556_278)
                                                                    with _roots.heap.statement_context:
                                                                        value_280 = local_t2p_l1036_fc230e2556_278
                                                                        value_281 = _Cell(value_280)
                                                                        _stmt_stack[-1].append(value_281)
                                                                        value_282 = "isolate"
                                                                        value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_282,))
                                                                        _stmt_stack[-1].append(value_283)
                                                                        value_284 = _Cell(value_283)
                                                                        _stmt_stack[-1].append(value_284)
                                                                        value_285 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_281, value_284)
                                                                        _stmt_stack[-1].append(value_285)
                                                                        local_t2p_l1037_810c09e7d3_285 = value_285
                                                                        _roots.scopes[-1].append(local_t2p_l1037_810c09e7d3_285)
                                                                    with _roots.heap.statement_context:
                                                                        value_287 = local_t2p_l1036_fc230e2556_278
                                                                        value_288 = _Cell(value_287)
                                                                        _stmt_stack[-1].append(value_288)
                                                                        value_289 = local_t2p_l1037_810c09e7d3_285
                                                                        value_290 = _Cell(value_289)
                                                                        _stmt_stack[-1].append(value_290)
                                                                        value_291 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_288, value_290)
                                                                        _stmt_stack[-1].append(value_291)
                                                                        local_t2p_l1038_e517f62b16_291 = value_291
                                                                        _roots.scopes[-1].append(local_t2p_l1038_e517f62b16_291)
                                                                    value_293 = local_t2p_l1038_e517f62b16_291
                                                                    value_294 = _Cell(value_293)
                                                                    _stmt_stack[-1].append(value_294)
                                                                    value_295 = local_t2p_l1036_fc230e2556_278
                                                                    value_296 = _Cell(value_295)
                                                                    _stmt_stack[-1].append(value_296)
                                                                    value_297 = local_t2p_l1037_810c09e7d3_285
                                                                    value_298 = _Cell(value_297)
                                                                    _stmt_stack[-1].append(value_298)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_299 = local_t2p_l1035_96afe2a29e_237
                                                                            value_300 = _Cell(value_299)
                                                                            _stmt_stack[-1].append(value_300)
                                                                            value_301 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_300)
                                                                            _stmt_stack[-1].append(value_301)
                                                                            value_302 = _Cell(value_301)
                                                                            _stmt_stack[-1].append(value_302)
                                                                            value_303 = _Cell("name")
                                                                            _stmt_stack[-1].append(value_303)
                                                                            value_304 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_302, value_303)
                                                                            _stmt_stack[-1].append(value_304)
                                                                            value_305 = _Cell(value_304)
                                                                            _stmt_stack[-1].append(value_305)
                                                                            value_306 = local_t2p_l1035_96afe2a29e_237
                                                                            value_307 = _Cell(value_306)
                                                                            _stmt_stack[-1].append(value_307)
                                                                            value_308 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_307)
                                                                            _stmt_stack[-1].append(value_308)
                                                                            value_309 = _Cell(value_308)
                                                                            _stmt_stack[-1].append(value_309)
                                                                            value_310 = _Cell("isolate")
                                                                            _stmt_stack[-1].append(value_310)
                                                                            value_311 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_309, value_310)
                                                                            _stmt_stack[-1].append(value_311)
                                                                            value_312 = _Cell(value_311)
                                                                            _stmt_stack[-1].append(value_312)
                                                                            value_313 = _roots.keep(_Vector([value_305, value_312], 2))
                                                                            local_t2p_l1039_1785849b0e_313 = _roots.bind(_Cell(value_313))
                                                                        value_315 = _roots.keep(local_t2p_l1039_1785849b0e_313)
                                                                        value_316 = value_315
                                                                    value_317 = _Cell(value_316)
                                                                    _stmt_stack[-1].append(value_317)
                                                                    value_318 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_294, value_296, value_298, value_317)
                                                                    _stmt_stack[-1].append(value_318)
                                                                    value_319 = value_318
                                                                value_320 = _Cell(value_319)
                                                                _stmt_stack[-1].append(value_320)
                                                                value_321 = _Cell("reflect")
                                                                _stmt_stack[-1].append(value_321)
                                                                value_322 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_320, value_321)
                                                                _stmt_stack[-1].append(value_322)
                                                                local_t2p_l1040_4a3a623d6b_322 = value_322
                                                                _roots.scopes[-1].append(local_t2p_l1040_4a3a623d6b_322)
                                                            with _roots.heap.statement_context:
                                                                value_324 = local_t2p_l1040_4a3a623d6b_322
                                                                value_325 = _Cell(value_324)
                                                                _stmt_stack[-1].append(value_325)
                                                                value_326 = "notify"
                                                                value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_326,))
                                                                _stmt_stack[-1].append(value_327)
                                                                value_328 = _Cell(value_327)
                                                                _stmt_stack[-1].append(value_328)
                                                                value_329 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_325, value_328)
                                                                _stmt_stack[-1].append(value_329)
                                                                local_t2p_l1041_ac7d1b4b58_329 = value_329
                                                                _roots.scopes[-1].append(local_t2p_l1041_ac7d1b4b58_329)
                                                            with _roots.heap.statement_context:
                                                                value_331 = local_t2p_l1040_4a3a623d6b_322
                                                                value_332 = _Cell(value_331)
                                                                _stmt_stack[-1].append(value_332)
                                                                value_333 = local_t2p_l1041_ac7d1b4b58_329
                                                                value_334 = _Cell(value_333)
                                                                _stmt_stack[-1].append(value_334)
                                                                value_335 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_332, value_334)
                                                                _stmt_stack[-1].append(value_335)
                                                                local_t2p_l1042_a61ab5391d_335 = value_335
                                                                _roots.scopes[-1].append(local_t2p_l1042_a61ab5391d_335)
                                                            value_337 = local_t2p_l1042_a61ab5391d_335
                                                            value_338 = _Cell(value_337)
                                                            _stmt_stack[-1].append(value_338)
                                                            value_339 = local_t2p_l1040_4a3a623d6b_322
                                                            value_340 = _Cell(value_339)
                                                            _stmt_stack[-1].append(value_340)
                                                            value_341 = local_t2p_l1041_ac7d1b4b58_329
                                                            value_342 = _Cell(value_341)
                                                            _stmt_stack[-1].append(value_342)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_343 = local_t2p_l1035_96afe2a29e_237
                                                                            value_344 = _Cell(value_343)
                                                                            _stmt_stack[-1].append(value_344)
                                                                            value_345 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_344)
                                                                            _stmt_stack[-1].append(value_345)
                                                                            value_346 = _Cell(value_345)
                                                                            _stmt_stack[-1].append(value_346)
                                                                            value_347 = _Cell("name")
                                                                            _stmt_stack[-1].append(value_347)
                                                                            value_348 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_346, value_347)
                                                                            _stmt_stack[-1].append(value_348)
                                                                            value_349 = _Cell(value_348)
                                                                            _stmt_stack[-1].append(value_349)
                                                                            value_350 = _roots.keep(_Vector([value_349], 1))
                                                                            local_t2p_l1043_5ebca06a31_350 = _roots.bind(_Cell(value_350))
                                                                        value_352 = _roots.keep(local_t2p_l1043_5ebca06a31_350)
                                                                        value_353 = value_352
                                                                    value_354 = _Cell(value_353)
                                                                    _stmt_stack[-1].append(value_354)
                                                                    value_355 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsArrayNew_63963____38fa4c4abc(state, value_354)
                                                                    _stmt_stack[-1].append(value_355)
                                                                    value_356 = _Cell(value_355)
                                                                    _stmt_stack[-1].append(value_356)
                                                                    value_357 = _roots.keep(_Vector([value_356], 1))
                                                                    local_t2p_l1044_8a09be45bd_357 = _roots.bind(_Cell(value_357))
                                                                value_359 = _roots.keep(local_t2p_l1044_8a09be45bd_357)
                                                                value_360 = value_359
                                                            value_361 = _Cell(value_360)
                                                            _stmt_stack[-1].append(value_361)
                                                            value_362 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_338, value_340, value_342, value_361)
                                                            _stmt_stack[-1].append(value_362)
                                                            value_363 = value_362
                                            value_228()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_364():
                                                nonlocal local_t2p_l1033_2226c52d3e_221
                                                _stmt_stack.append([])
                                                try:
                                                    value_365 = local_t2p_l1032_ef2c76b35d_216.get()
                                                    _stmt_stack[-1].append(value_365)
                                                    value_366 = _Cell(value_365)
                                                    _stmt_stack[-1].append(value_366)
                                                    value_367 = local_t2p_l1033_2226c52d3e_221
                                                    value_368 = value_367 + 1.0
                                                    value_369 = _Cell(value_368)
                                                    _stmt_stack[-1].append(value_369)
                                                    value_370 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfNext_284618____f72e68ef71(state, value_366, value_369)
                                                    local_t2p_l1033_2226c52d3e_221 = value_370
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
                                            value_364()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_224:
                                if value_224.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1045_ab2d5a769b_370 = _roots.bind(_Cell(value_224.value))
                                        with _roots.heap.statement_context:
                                            value_372 = None
                                            try:
                                                try:
                                                    def value_374():
                                                        nonlocal local_t2p_l1033_2226c52d3e_221
                                                        with _roots.heap.statement_context:
                                                            value_375 = local_t2p_l1032_ef2c76b35d_216.get()
                                                            _stmt_stack[-1].append(value_375)
                                                            value_376 = _Cell(value_375)
                                                            _stmt_stack[-1].append(value_376)
                                                            value_377 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_283766____06fd5fbe8f(state, value_376)
                                                    value_374()
                                                except _Thrown as value_373:
                                                    if value_373.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1046_8a5979f102_377 = _roots.bind(_Cell(value_373.value))
                                                    else:
                                                        raise
                                            except BaseException as value_373:
                                                value_372 = value_373
                                            if not isinstance(value_372, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_372):
                                                        pass
                                                except BaseException as value_373:
                                                    value_372 = value_373
                                            if value_372 is not None:
                                                raise value_372
                                        _stmt_stack.append([])
                                        try:
                                            value_379 = local_t2p_l1045_ab2d5a769b_370.get()
                                            _stmt_stack[-1].append(value_379)
                                            raise _Thrown("_exception_e18b50ad06c684", value_379, True)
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
                                else:
                                    raise
                        except BaseException as value_224:
                            value_223 = value_224
                        if not isinstance(value_223, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_223):
                                    _stmt_stack.append([])
                                    try:
                                        value_380 = local_t2p_l1032_ef2c76b35d_216.get()
                                        _stmt_stack[-1].append(value_380)
                                        value_381 = _Cell(value_380)
                                        _stmt_stack[-1].append(value_381)
                                        value_382 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_283766____06fd5fbe8f(state, value_381)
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
                            except BaseException as value_224:
                                value_223 = value_224
                        if value_223 is not None:
                            raise value_223
            _stmt_stack.append([])
            try:
                value_383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_383)
                raise _Return(value_383)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2278_3d55202210 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2278_3d55202210(state, local_t2p_l1157_6c11c070c5_0, local_t2p_l1158_8d21511e14_1, local_t2p_l1159_12f04476ea_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2278_3d55202210"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2278_3d55202210, unit_065c0f55de4e, unit_4d89f1d7a209
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2278_3d55202210:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2278_3d55202210 = True
    with state._heap.frame(state, (local_t2p_l1157_6c11c070c5_0, local_t2p_l1158_8d21511e14_1, local_t2p_l1159_12f04476ea_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1157_6c11c070c5_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1158_8d21511e14_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1159_12f04476ea_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(0.0)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101821____add279c5ed(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_method_22_fc1a4e54cd(state, value_5, value_7, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_23_8726f1aad5 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_23_8726f1aad5(state, local_t2p_l1176_0132ea759c_0, local_t2p_l1177_430b8f22ad_1, local_t2p_l1178_c094519707_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_23_8726f1aad5"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_23_8726f1aad5, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ab73eb7c742f, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_23_8726f1aad5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_23_8726f1aad5 = True
    with state._heap.frame(state, (local_t2p_l1176_0132ea759c_0, local_t2p_l1177_430b8f22ad_1, local_t2p_l1178_c094519707_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("fiber")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(False)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l1179_e093c216ba_6 = value_6
                _roots.scopes[-1].append(local_t2p_l1179_e093c216ba_6)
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
                value_8 = local_t2p_l1179_e093c216ba_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1177_430b8f22ad_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("ctx")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("fiber")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_17)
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l1179_e093c216ba_6
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("context")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l1180_69ee3a64e9_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l1180_69ee3a64e9_24)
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
                        value_26 = local_t2p_l1180_69ee3a64e9_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = "waterfall"
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_27, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l1181_a60fc97425_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l1181_a60fc97425_31)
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
                        value_33 = local_t2p_l1180_69ee3a64e9_24
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l1181_a60fc97425_31
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_34, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l1182_251035fd7c_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l1182_251035fd7c_37)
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
                    value_39 = local_t2p_l1182_251035fd7c_37
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l1180_69ee3a64e9_24
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l1181_a60fc97425_31
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_45 = "internal/config"
                            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = local_t2p_l1179_e093c216ba_6
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell("")
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(0.0)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell("")
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(False)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(True)
                            _stmt_stack[-1].append(value_56)
                            value_57 = local_t2p_l1176_0132ea759c_0.get()
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = local_t2p_l1178_c094519707_2.get()
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            def value_61(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_2392_8331b7290d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_62 = capture0.get()
                                    value_63 = _Cell(value_62)
                                    value_64 = capture1.get()
                                    value_65 = _storage._copy_e18b50ad06c684(value_64, True)
                                    value_66 = _Cell(value_65)
                                    return value_61(value_63, value_66)
                                return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_2392_8331b7290d, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_call_2392_8331b7290d), (state, capture0, capture1,))
                            value_67 = _roots.keep(value_61(value_58, value_60))
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_52, value_53, value_54, value_55, value_56, value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = _roots.keep(_Vector([value_47, value_51, value_70], 3))
                            local_t2p_l1183_8fe28f77ba_71 = _roots.bind(_Cell(value_71))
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
                        value_73 = _roots.keep(local_t2p_l1183_8fe28f77ba_71)
                        value_74 = value_73
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_40, value_42, value_44, value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = value_76
                _roots.operands[0].append(value_77)
                return value_77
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
                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_78)
                return value_78
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2466_8ef3fd2a3f = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2466_8ef3fd2a3f(state, local_t2p_l1205_51ff5ca962_0, local_t2p_l1206_497353d60a_1, local_t2p_l1207_58134b0d4f_2, local_t2p_l1208_bb5100fe78_3, local_t2p_l1209_2e2e786e38_4, local_t2p_l1210_f2562269ef_5, local_t2p_l1211_2004cbb1f3_6):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2466_8ef3fd2a3f"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2466_8ef3fd2a3f, unit_2f3b6f3333d2
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2466_8ef3fd2a3f:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2466_8ef3fd2a3f = True
    with state._heap.frame(state, (local_t2p_l1205_51ff5ca962_0, local_t2p_l1206_497353d60a_1, local_t2p_l1207_58134b0d4f_2, local_t2p_l1208_bb5100fe78_3, local_t2p_l1209_2e2e786e38_4, local_t2p_l1210_f2562269ef_5, local_t2p_l1211_2004cbb1f3_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1205_51ff5ca962_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1206_497353d60a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1207_58134b0d4f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1211_2004cbb1f3_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1208_bb5100fe78_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1209_2e2e786e38_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_fn_24668__ae9fe5b99c(state, value_9, value_11, value_13, value_15, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_ff8269df65 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_239_ff8269df65(state, local_t2p_l1270_8ea8a6f395_0, local_t2p_l1271_b9456dd8da_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_239_ff8269df65"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_ff8269df65, unit_a28d0c353178, unit_dcd72f028c34
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_ff8269df65:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_239_ff8269df65 = True
    with state._heap.frame(state, (local_t2p_l1270_8ea8a6f395_0, local_t2p_l1271_b9456dd8da_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1271_b9456dd8da_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1270_8ea8a6f395_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_239_66b3dbd529(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_239_66b3dbd529, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_239_66b3dbd529), (state, capture0,))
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_3be686083e = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_253_3be686083e(state, local_t2p_l1416_b1b9360b0e_0, local_t2p_l1417_99a0287a9e_1, local_t2p_l1418_902e7ed3e9_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_253_3be686083e"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_3be686083e, unit_a28d0c353178, unit_ab73eb7c742f
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_3be686083e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_3be686083e = True
    with state._heap.frame(state, (local_t2p_l1416_b1b9360b0e_0, local_t2p_l1417_99a0287a9e_1, local_t2p_l1418_902e7ed3e9_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1418_902e7ed3e9_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("reason_25577")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1418_902e7ed3e9_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_5, value_6, value_10)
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
                value_12 = local_t2p_l1418_902e7ed3e9_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1416_b1b9360b0e_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1417_99a0287a9e_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_253_5d9dbba55a(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _Cell(value_22)
                        return value_18(value_21, value_23)
                    return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_253_5d9dbba55a, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_253_5d9dbba55a), (state, capture0, capture1,))
                value_24 = _roots.keep(value_18(value_15, value_17))
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_25)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_3392be2403 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_253_3392be2403(state, local_t2p_l1467_43e691ddd3_0, local_t2p_l1468_99361554e0_1, local_t2p_l1469_c888454b4f_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_253_3392be2403"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_3392be2403, unit_4d00454b338b, unit_5b13a77dc822, unit_5f1acd6a945c, unit_a28d0c353178, unit_ab73eb7c742f, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_3392be2403:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_253_3392be2403 = True
    with state._heap.frame(state, (local_t2p_l1467_43e691ddd3_0, local_t2p_l1468_99361554e0_1, local_t2p_l1469_c888454b4f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1469_c888454b4f_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("composeError")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("composeError")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_7, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_14 = _Cell("")
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(1.0)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l1469_c888454b4f_2.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("dispose_25344")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l1468_99361554e0_1.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        def value_23(capture0, capture1):
                            def invoke(argument2, argument3):
                                return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_38137c5363(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_24 = capture0.get()
                                value_25 = _Cell(value_24)
                                value_26 = capture1.get()
                                value_27 = _Cell(value_26)
                                return value_23(value_25, value_27)
                            return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_38137c5363, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_38137c5363), (state, capture0, capture1,))
                        value_28 = _roots.keep(value_23(value_20, value_22))
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsAsyncFunction_72145____46fafa8922(state, value_14, value_15, value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l1469_c888454b4f_2.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("_runner")
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_35, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell("getOuterStack")
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_38, value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _roots.keep(_Vector([value_31, value_41], 2))
                        local_t2p_l1470_f9526dd42e_42 = _roots.bind(_Cell(value_42))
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
                    value_44 = _roots.keep(local_t2p_l1470_f9526dd42e_42)
                    value_45 = value_44
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("composeError")
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(True)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsCallSource_90212____7ac7db4136(state, value_11, value_13, value_46, value_47, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_50)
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
                value_52 = local_t2p_l1469_c888454b4f_2.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l1467_43e691ddd3_0.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l1468_99361554e0_1.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                def value_58(capture0, capture1):
                    def invoke(argument2):
                        return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_253_c63eeda367(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_59 = capture0.get()
                        value_60 = _storage._copy_e18b50ad06c684(value_59, True)
                        value_61 = _Cell(value_60)
                        value_62 = capture1.get()
                        value_63 = _Cell(value_62)
                        return value_58(value_61, value_63)
                    return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_253_c63eeda367, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_253_c63eeda367), (state, capture0, capture1,))
                value_64 = _roots.keep(value_58(value_55, value_57))
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_53, value_65)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_b2f1249ba4 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_248_b2f1249ba4(state, local_t2p_l1521_01997123cb_0, local_t2p_l1522_212f692a1a_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_248_b2f1249ba4"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_b2f1249ba4, unit_065c0f55de4e, unit_73e301235121, unit_7b3fe7ddb961, unit_7d0fb497d195, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_b2f1249ba4:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_3 as unit_065c0f55de4e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_248_b2f1249ba4 = True
    with state._heap.frame(state, (local_t2p_l1521_01997123cb_0, local_t2p_l1522_212f692a1a_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1522_212f692a1a_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_5 = _Vector([], 0)
                                local_t2p_l1523_60ece38d42_5 = _roots.bind(_Cell(value_5))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_7 = _roots.keep(local_t2p_l1523_60ece38d42_5)
                                value_8 = _Cell(value_7)
                                _stmt_stack[-1].append(value_8)
                                value_9 = local_t2p_l1522_212f692a1a_1.get()
                                _stmt_stack[-1].append(value_9)
                                value_10 = _Cell(value_9)
                                _stmt_stack[-1].append(value_10)
                                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = _Cell("provisions")
                                _stmt_stack[-1].append(value_13)
                                value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_12, value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_73e301235121.fn_t2p_rt_core_ts_jsSpreadInto_287229____f4274b8655(state, value_8, value_15)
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
                            value_17 = _roots.keep(local_t2p_l1523_60ece38d42_5)
                            value_18 = value_17
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsArrayNew_63963____38fa4c4abc(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l1524_0d5aecad37_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l1524_0d5aecad37_20)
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
                        value_22 = local_t2p_l1524_0d5aecad37_20
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = "some"
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_23, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l1525_6ce5f32d6a_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l1525_6ce5f32d6a_27)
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
                        value_29 = local_t2p_l1524_0d5aecad37_20
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l1525_6ce5f32d6a_27
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_30, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l1526_ae5860fdbb_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l1526_ae5860fdbb_33)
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
                    value_35 = local_t2p_l1526_ae5860fdbb_33
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l1524_0d5aecad37_20
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l1525_6ce5f32d6a_27
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_41 = _Cell("")
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(1.0)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell("")
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(False)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(True)
                            _stmt_stack[-1].append(value_45)
                            value_46 = local_t2p_l1521_01997123cb_0.get()
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            def value_48(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_2514_a3c604210a(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_49 = capture0.get()
                                    value_50 = _Cell(value_49)
                                    return value_48(value_50)
                                return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_2514_a3c604210a, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_2514_a3c604210a), (state, capture0,))
                            value_51 = _roots.keep(value_48(value_47))
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_69247____948cef9c8f(state, value_41, value_42, value_43, value_44, value_45, value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _roots.keep(_Vector([value_54], 1))
                            local_t2p_l1527_b5c3df7bb0_55 = _roots.bind(_Cell(value_55))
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
                        value_57 = _roots.keep(local_t2p_l1527_b5c3df7bb0_55)
                        value_58 = value_57
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_36, value_38, value_40, value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = value_60
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_62)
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
                value_64 = local_t2p_l1522_212f692a1a_1.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l1521_01997123cb_0.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                def value_68(capture0):
                    def invoke(argument1):
                        return unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_248_86ca3fb885(state, capture0, _Cell(argument1))
                    def clone():
                        value_69 = capture0.get()
                        value_70 = _Cell(value_69)
                        return value_68(value_70)
                    return _Function(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_248_86ca3fb885, invoke, clone, state._function_code(unit_065c0f55de4e.fn_vendor_cordis_src_fiber_ts_t2p_async_248_86ca3fb885), (state, capture0,))
                value_71 = _roots.keep(value_68(value_67))
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_65, value_72)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_267_089c084a76 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_267_089c084a76(state, local_t2p_l1612_1332455529_0, local_t2p_l1613_74a1aac59d_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_267_089c084a76"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_267_089c084a76, unit_a28d0c353178, unit_a3f5c78ce292, unit_ab73eb7c742f, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_267_089c084a76:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_267_089c084a76 = True
    with state._heap.frame(state, (local_t2p_l1612_1332455529_0, local_t2p_l1613_74a1aac59d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l1613_74a1aac59d_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("fiber_26761")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        local_t2p_l1614_dc3e676bc8_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l1614_dc3e676bc8_6)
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
                        value_8 = local_t2p_l1614_dc3e676bc8_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "assertActive"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l1615_5019fb7d16_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l1615_5019fb7d16_13)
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
                        value_15 = local_t2p_l1614_dc3e676bc8_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l1615_5019fb7d16_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l1616_53e1bde191_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l1616_53e1bde191_19)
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
                    value_21 = local_t2p_l1616_53e1bde191_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l1614_dc3e676bc8_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l1615_5019fb7d16_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        try:
                            value_27 = _Vector([], 0)
                            local_t2p_l1617_f1611a09e7_27 = _roots.bind(_Cell(value_27))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_29 = _roots.keep(local_t2p_l1617_f1611a09e7_27)
                        value_30 = value_29
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_22, value_24, value_26, value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = value_32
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
                value_34 = local_t2p_l1613_74a1aac59d_1.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l1612_1332455529_0.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                def value_38(capture0):
                    def invoke(argument1):
                        return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_267_601d650eb7(state, capture0, _Cell(argument1))
                    def clone():
                        value_39 = capture0.get()
                        value_40 = _Cell(value_39)
                        return value_38(value_40)
                    return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_267_601d650eb7, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_267_601d650eb7), (state, capture0,))
                value_41 = _roots.keep(value_38(value_37))
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_35, value_42)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_2d1e42c17a = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_980_2d1e42c17a(state, local_t2p_l1906_a90da381cf_0, local_t2p_l1907_0528553063_1, local_t2p_l1908_5cafaa0419_2, local_t2p_l1909_ee6cc7fb0c_3, local_t2p_l1910_b534dde5ce_4) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_980_2d1e42c17a"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_2d1e42c17a, unit_a0a667bbea49, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_2d1e42c17a:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_980_2d1e42c17a = True
    with state._heap.frame(state, (local_t2p_l1906_a90da381cf_0, local_t2p_l1907_0528553063_1, local_t2p_l1908_5cafaa0419_2, local_t2p_l1909_ee6cc7fb0c_3, local_t2p_l1910_b534dde5ce_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1910_b534dde5ce_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1906_a90da381cf_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1907_0528553063_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1908_5cafaa0419_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1909_ee6cc7fb0c_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_980_e41ba03a6c(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_17 = capture0.get()
                        value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                        value_19 = _Cell(value_18)
                        value_20 = capture1.get()
                        value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                        value_22 = _Cell(value_21)
                        value_23 = capture2.get()
                        value_24 = _Cell(value_23)
                        value_25 = capture3.get()
                        value_26 = _Cell(value_25)
                        return value_16(value_19, value_22, value_24, value_26)
                    return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_980_e41ba03a6c, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_async_980_e41ba03a6c), (state, capture0, capture1, capture2, capture3,))
                value_27 = _roots.keep(value_16(value_9, value_11, value_13, value_15))
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_28)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_11610__9140c87716 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_11610__9140c87716(state, local_t2p_l1995_68253e7ea1_0, local_t2p_l1996_356c446084_1, local_t2p_l1997_acde40acd6_2, local_t2p_l1998_b44d98d499_3, local_t2p_l1999_8519d420e3_4, local_t2p_l2000_20f210833c_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_11610__9140c87716"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_11610__9140c87716, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_11610__9140c87716:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_11610__9140c87716 = True
    with state._heap.frame(state, (local_t2p_l1995_68253e7ea1_0, local_t2p_l1996_356c446084_1, local_t2p_l1997_acde40acd6_2, local_t2p_l1998_b44d98d499_3, local_t2p_l1999_8519d420e3_4, local_t2p_l2000_20f210833c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l1996_356c446084_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("ctx")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("logger")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsGet_39012____fd669cfbf1(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l2001_7ef093e21e_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l2001_7ef093e21e_13)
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
                        value_15 = local_t2p_l2001_7ef093e21e_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "error"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_2959aa86f3(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l2002_46b133a14b_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l2002_46b133a14b_20)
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
                        value_22 = local_t2p_l2001_7ef093e21e_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l2002_46b133a14b_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsGetProperty_39229____052027f0e0(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l2003_7af383778a_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l2003_7af383778a_26)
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
                    value_28 = local_t2p_l2003_7af383778a_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l2001_7ef093e21e_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l2002_46b133a14b_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = local_t2p_l2000_20f210833c_5.get()
                            value_35 = _Cell(value_34)
                            value_36 = _Vector([value_35], 1)
                            local_t2p_l2004_c38ca3cb0f_36 = _roots.bind(_Cell(value_36))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l2004_c38ca3cb0f_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_e1a53335a3(state, value_29, value_31, value_33, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
                _roots.operands[0].append(value_42)
                return value_42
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_d6f08744b8 = False
def fn_vendor_cordis_src_fiber_ts_t2p_module_re_d6f08744b8(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_module_re_d6f08744b8"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_d6f08744b8, unit_adc6ddd27694
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_d6f08744b8:
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_d6f08744b8 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_fiber_ts__initializati_6cd9713512 = False
def fn_vendor_cordis_src_fiber_ts__initializati_6cd9713512(state) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts__initializati_6cd9713512"
    global _linked_fn_vendor_cordis_src_fiber_ts__initializati_6cd9713512, unit_46d50e75275d, unit_5f1acd6a945c, unit_adc6ddd27694, unit_cb6cd422308a, unit_d8d0bbb06088, unit_f12dc68dab1e, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts__initializati_6cd9713512:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts__initializati_6cd9713512 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_module_de_0353123032(state)
                    def clone():
                        return value_3()
                    return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_module_de_0353123032, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_module_de_0353123032), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_module_bo_61e4ddda1b(state)
                    def clone():
                        return value_6()
                    return _Function(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_module_bo_61e4ddda1b, invoke, clone, state._function_code(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_module_bo_61e4ddda1b), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_2, value_5, value_8)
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
                value_10 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_module_ex_b7a8ae46dd(state)
                    def clone():
                        return value_12()
                    return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_module_ex_b7a8ae46dd, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_module_ex_b7a8ae46dd), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_module_im_39851cb6bb(state)
                    def clone():
                        return value_15()
                    return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_module_im_39851cb6bb, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_module_im_39851cb6bb), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_11, value_14, value_17)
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
                value_19 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("vendor/cordis/src/fiber.ts")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_20, value_21)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_5282be3b31 = False
def fn_vendor_cordis_src_fiber_ts_t2p_module_re_5282be3b31(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_module_re_5282be3b31"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_5282be3b31, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_5282be3b31:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_5282be3b31 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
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
