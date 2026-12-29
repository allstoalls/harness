# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_aeaac54de4 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_aeaac54de4(state, local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_aeaac54de4"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_aeaac54de4, unit_9d21cac6e44f, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_aeaac54de4:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_0 as unit_9d21cac6e44f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_aeaac54de4 = True
    with state._heap.frame(state, (local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l107_4e12ac27c8_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l108_d9cd7b3475_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l108_d9cd7b3475_5)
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
                        value_7 = "modules"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                        local_t2p_l109_9cb708f1bd_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l109_9cb708f1bd_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_10 = local_t2p_l107_4e12ac27c8_1.get()
                            _stmt_stack[-1].append(value_10)
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell("modules_3508")
                            _stmt_stack[-1].append(value_12)
                            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_11, value_12)
                            _stmt_stack[-1].append(value_13)
                            local_t2p_l110_ea352cdc7a_13 = value_13
                            _roots.scopes[-1].append(local_t2p_l110_ea352cdc7a_13)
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
                            value_15 = local_t2p_l108_d9cd7b3475_5
                            value_16 = _Cell(value_15)
                            _stmt_stack[-1].append(value_16)
                            value_17 = local_t2p_l109_9cb708f1bd_8
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l110_ea352cdc7a_13
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(True)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_16, value_18, value_20, value_21)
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
                        value_23 = local_t2p_l110_ea352cdc7a_13
                        value_24 = value_23
                    value_25 = _roots.keep(value_24)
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
                value_26 = local_t2p_l107_4e12ac27c8_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l106_ce297db04e_0.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                def value_30(capture0):
                    def invoke(argument1):
                        return unit_9d21cac6e44f.fn_packages_client_web_src_boot_ts_t2p_asyn_a94aedc261(state, capture0, _Cell(argument1))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _Cell(value_31)
                        return value_30(value_32)
                    return _Function(unit_9d21cac6e44f.fn_packages_client_web_src_boot_ts_t2p_asyn_a94aedc261, invoke, clone, state._function_code(unit_9d21cac6e44f.fn_packages_client_web_src_boot_ts_t2p_asyn_a94aedc261), (state, capture0,))
                value_33 = _roots.keep(value_30(value_29))
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_27, value_34)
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

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_6c0bb5ddbc = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_6c0bb5ddbc(state, local_t2p_l176_e12fe5541c_0, local_t2p_l177_6943ff4e80_1) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_6c0bb5ddbc"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_6c0bb5ddbc, unit_a28d0c353178, unit_de94e0138970
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_6c0bb5ddbc:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_6 as unit_de94e0138970
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_6c0bb5ddbc = True
    with state._heap.frame(state, (local_t2p_l176_e12fe5541c_0, local_t2p_l177_6943ff4e80_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l177_6943ff4e80_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l176_e12fe5541c_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_asyn_05141864c4(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_asyn_05141864c4, invoke, clone, state._function_code(unit_de94e0138970.fn_packages_client_web_src_boot_ts_t2p_asyn_05141864c4), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(1.0)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_4, value_11, value_12)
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

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_4d4829db68 = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_4d4829db68(state, local_t2p_l199_7c77063e68_0, local_t2p_l200_41909c15b8_1) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_4d4829db68"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_4d4829db68, unit_97fa23a61177, unit_a28d0c353178, unit_b90ca878708d
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_4d4829db68:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_2 as unit_97fa23a61177
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_f as unit_b90ca878708d
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_4d4829db68 = True
    with state._heap.frame(state, (local_t2p_l199_7c77063e68_0, local_t2p_l200_41909c15b8_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l200_41909c15b8_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l199_7c77063e68_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_c5fdf87396(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_c5fdf87396, invoke, clone, state._function_code(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_asyn_c5fdf87396), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushFinally_20355_6e2fc1502b(state, value_4, value_11)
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
                value_13 = local_t2p_l200_41909c15b8_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l199_7c77063e68_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17(capture0):
                    def invoke(argument1):
                        return unit_97fa23a61177.fn_packages_client_web_src_boot_ts_t2p_asyn_ac3f59836a(state, capture0, _Cell(argument1))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _Cell(value_18)
                        return value_17(value_19)
                    return _Function(unit_97fa23a61177.fn_packages_client_web_src_boot_ts_t2p_asyn_ac3f59836a, invoke, clone, state._function_code(unit_97fa23a61177.fn_packages_client_web_src_boot_ts_t2p_asyn_ac3f59836a), (state, capture0,))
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

_linked_fn_packages_client_web_src_boot_ts_t2p_asyn_5f67f4b9db = False
def fn_packages_client_web_src_boot_ts_t2p_asyn_5f67f4b9db(state, local_t2p_l233_e0ea624ee3_0, local_t2p_l234_99f8724dff_1) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_asyn_5f67f4b9db"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_5f67f4b9db, unit_9d21cac6e44f, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_5f67f4b9db:
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_0 as unit_9d21cac6e44f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_web_src_boot_ts_t2p_asyn_5f67f4b9db = True
    with state._heap.frame(state, (local_t2p_l233_e0ea624ee3_0, local_t2p_l234_99f8724dff_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l234_99f8724dff_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l235_26c22d455c_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l235_26c22d455c_5)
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
                        value_7 = local_t2p_l235_26c22d455c_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = "stopDragRecall"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l236_fe30b3e5b5_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l236_fe30b3e5b5_12)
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
                        value_14 = local_t2p_l235_26c22d455c_5
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l236_fe30b3e5b5_12
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_15, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l237_c486ecb3d7_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l237_c486ecb3d7_18)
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
                    value_20 = local_t2p_l237_c486ecb3d7_18
                    value_21 = value_20.tag
                    value_22 = value_21 == 0
                    value_23 = value_22
                    if not value_22:
                        value_24 = local_t2p_l237_c486ecb3d7_18
                        value_25 = value_24.tag
                        value_26 = value_25 == 1
                        value_23 = value_26
                    if value_23:
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_28)
                        value_27 = value_28
                    else:
                        value_29 = local_t2p_l237_c486ecb3d7_18
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l235_26c22d455c_5
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l236_fe30b3e5b5_12
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        with _roots.heap.scope_context:
                            try:
                                value_35 = _Vector([], 0)
                                local_t2p_l238_82cc8a8f4f_35 = _roots.bind(_Cell(value_35))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_37 = _roots.keep(local_t2p_l238_82cc8a8f4f_35)
                            value_38 = value_37
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_30, value_32, value_34, value_39)
                        _stmt_stack[-1].append(value_40)
                        value_27 = value_40
                    value_41 = _roots.keep(value_27)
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
                value_42 = local_t2p_l234_99f8724dff_1.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l233_e0ea624ee3_0.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                def value_46(capture0):
                    def invoke(argument1):
                        return unit_9d21cac6e44f.fn_packages_client_web_src_boot_ts_t2p_asyn_78ee7a4afa(state, capture0, _Cell(argument1))
                    def clone():
                        value_47 = capture0.get()
                        value_48 = _Cell(value_47)
                        return value_46(value_48)
                    return _Function(unit_9d21cac6e44f.fn_packages_client_web_src_boot_ts_t2p_asyn_78ee7a4afa, invoke, clone, state._function_code(unit_9d21cac6e44f.fn_packages_client_web_src_boot_ts_t2p_asyn_78ee7a4afa), (state, capture0,))
                value_49 = _roots.keep(value_46(value_45))
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_43, value_50)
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

_linked_fn_packages_client_web_src_boot_ts_t2p_fn_5_41e20b769e = False
def fn_packages_client_web_src_boot_ts_t2p_fn_5_41e20b769e(state, local_t2p_l250_56655f14ae_0, local_t2p_l251_ee109d0e5e_1, local_t2p_l252_8ef0626be3_2, local_t2p_l253_976a7ba71d_3, local_t2p_l254_9eb1c5a67d_4):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_fn_5_41e20b769e"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_fn_5_41e20b769e, unit_ac73ed8aef22
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_fn_5_41e20b769e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_packages_client_web_src_boot_ts_t2p_fn_5_41e20b769e = True
    with state._heap.frame(state, (local_t2p_l250_56655f14ae_0, local_t2p_l251_ee109d0e5e_1, local_t2p_l252_8ef0626be3_2, local_t2p_l253_976a7ba71d_3, local_t2p_l254_9eb1c5a67d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l254_9eb1c5a67d_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("immediately")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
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

_linked_fn_packages_client_web_src_boot_ts__initial_d74fbf4d45 = False
def fn_packages_client_web_src_boot_ts__initial_d74fbf4d45(state) -> None:
    "Generated function: fn_packages_client_web_src_boot_ts__initial_d74fbf4d45"
    global _linked_fn_packages_client_web_src_boot_ts__initial_d74fbf4d45, unit_5f1acd6a945c, unit_b90ca878708d, unit_cddec741b7ca, unit_d8d0bbb06088, unit_d92e9b45c96d, unit_fa6768f26563, unit_ff604e797b52
    if not _linked_fn_packages_client_web_src_boot_ts__initial_d74fbf4d45:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_f as unit_b90ca878708d
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_e as unit_cddec741b7ca
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from harness._translated.units.packages.client.web.src import boot_14a7c3d731 as unit_d92e9b45c96d
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.packages.client.web.src.boot_14a7c3d731.functions import part_7 as unit_ff604e797b52
        _linked_fn_packages_client_web_src_boot_ts__initial_d74fbf4d45 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_web_src_boot_ts_t2p_modu_3733135614.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_modu_fc9193c916(state)
                    def clone():
                        return value_3()
                    return _Function(unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_modu_fc9193c916, invoke, clone, state._function_code(unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_modu_fc9193c916), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_modu_45481157b1(state)
                    def clone():
                        return value_6()
                    return _Function(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_modu_45481157b1, invoke, clone, state._function_code(unit_b90ca878708d.fn_packages_client_web_src_boot_ts_t2p_modu_45481157b1), (state, ))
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
                value_10 = state.global_packages_client_web_src_boot_ts_t2p_modu_3733135614.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_modu_5c2102435c(state)
                    def clone():
                        return value_12()
                    return _Function(unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_modu_5c2102435c, invoke, clone, state._function_code(unit_cddec741b7ca.fn_packages_client_web_src_boot_ts_t2p_modu_5c2102435c), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_modu_d48593c3cc(state)
                    def clone():
                        return value_15()
                    return _Function(unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_modu_d48593c3cc, invoke, clone, state._function_code(unit_ff604e797b52.fn_packages_client_web_src_boot_ts_t2p_modu_d48593c3cc), (state, ))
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
                value_19 = state.global_packages_client_web_src_boot_ts_t2p_modu_3733135614.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("packages/client/web/src/boot.ts")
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

_linked_fn_packages_client_web_src_boot_ts_t2p_modu_82e62f3b9e = False
def fn_packages_client_web_src_boot_ts_t2p_modu_82e62f3b9e(state):
    "Generated function: fn_packages_client_web_src_boot_ts_t2p_modu_82e62f3b9e"
    global _linked_fn_packages_client_web_src_boot_ts_t2p_modu_82e62f3b9e, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_boot_ts_t2p_modu_82e62f3b9e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_boot_ts_t2p_modu_82e62f3b9e = True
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
